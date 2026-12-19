# Check a complete run, optionally compare the four outcome columns to a second
# CSV, and optionally save new summary files. Requires only standard R packages.
# Rscript --vanilla analyze.R [run_dir] [other_results.csv or -] [new_summary_dir]
args <- commandArgs(TRUE)
if(length(args)>3L) stop("See the usage at the top of analyze.R.")
arg <- function(i, default) if(length(args)>=i) args[i] else default
here <- dirname(normalizePath(sub("^--file=", "", grep("^--file=", commandArgs(), value=TRUE))))
folder <- arg(1,file.path(here,"results"))
other <- arg(2,"-")
dest <- arg(3,NULL)
tolerance <- 1e-10 # percentage points, to allow for decimal serialization
cols <- c("test_err_pct","nonzero_pct","test_err_last_pct","nonzero_last_pct")
methods <- c("sgd","truncated_grad","stabilized")
read_scores <- function(path) {
  s <- read.csv(path,stringsAsFactors=FALSE)
  stopifnot(nrow(s)==150L, all(c("seed","method",cols) %in% names(s)),
            setequal(s$seed,1:50),setequal(s$method,methods),
            all(table(s$seed,s$method)==1))
  if ("note" %in% names(s)) stopifnot(all(is.na(s$note) | s$note==""))
  x <- as.matrix(s[cols])
  stopifnot(is.numeric(x),all(is.finite(x)), min(x)>=0, max(x)<=100)
  s[order(s$seed,match(s$method,methods)),c("seed","method",cols)]
}
s <- read_scores(file.path(folder,"results.csv"))
b <- s[s$method!="stabilized",]
stopifnot(all(b$test_err_pct==b$test_err_last_pct),all(b$nonzero_pct==b$nonzero_last_pct))
z <- s[s$method=="stabilized",]
cp <- read.csv(file.path(folder,"stabilized_checkpoints.csv"))
stopifnot(identical(names(cp),c("seed","burst","chain","errors","nonzero")),
          all(is.finite(as.matrix(cp))),all(cp==floor(as.matrix(cp))),
          setequal(cp$seed,1:50),all(cp$chain %in% 1:4),
          all(cp$errors>=0 & cp$errors<=300),all(cp$nonzero>=0 & cp$nonzero<=7751))
# Reconstruct the two different summaries from the original integer counts.
checks <- do.call(rbind,lapply(1:50, function(i) {
  a <- cp[cp$seed==i,]
  stopifnot(setequal(a$burst,seq_len(max(a$burst))),max(a$burst)%%5==0,
            length(unique(a$chain))==4,all(table(a$burst,a$chain)==1))
  last <- a[a$burst==max(a$burst),]
  v <- 100*c(min(a$errors)/300, min(a$nonzero)/7751,
             mean(last$errors)/300, mean(last$nonzero)/7751)
  stopifnot(max(abs(v-as.numeric(z[i,cols])))<=tolerance)
  data.frame(seed=i,bursts=max(a$burst),chain_burst_pairs=nrow(a),
             minima_coincide=any(a$errors==min(a$errors) & a$nonzero==min(a$nonzero)),
             min_errors=min(a$errors),min_nonzero=min(a$nonzero),
             fewest_nonzero_at_min_errors=min(a$nonzero[a$errors==min(a$errors)]),
             fewest_errors_at_min_nonzero=min(a$errors[a$nonzero==min(a$nonzero)]),
             final_error_below_both=v[3] < min(b$test_err_pct[b$seed==i])-tolerance,
             final_minus_min_error_pp=v[3]-v[1])
}))
stats <- function(m,last=FALSE) {
  sub <- s[s$method==m,]
  pair <- if(last) cols[3:4] else cols[1:2]
  e <- sub[[pair[1]]]
  n <- sub[[pair[2]]]
  rule <- if(m!="stabilized") "last_recorded" else if(last) "final_chain_mean" else "separate_minima"
  data.frame(method=m,rule=rule,seeds=nrow(sub),mean_error_pct=mean(e),sd_error_pp=sd(e),
             mean_nonzero_pct=mean(n),sd_nonzero_pp=sd(n))
}
summary_table <- rbind(stats("sgd"),stats("truncated_grad"),stats("stabilized"),stats("stabilized",TRUE))
out <- c("All 150 seed and method pairs are present once with four finite outcomes each.",
         sprintf("Verified the stabilized metrics from %d checkpoints across 50 seeds.",nrow(cp)),
         sprintf("The minimum error and minimum weight count shared a checkpoint in %d of 50 seeds.",
                 sum(checks$minima_coincide)),
         sprintf("No single checkpoint achieved both minima in %d of 50 seeds.",sum(!checks$minima_coincide)),
         sprintf("The final mean error was below both baselines in %d of 50 seeds.",sum(checks$final_error_below_both)),
         sprintf("Final mean minus minimum error averaged %.4f percentage points (range %.4f to %.4f).",
                 mean(checks$final_minus_min_error_pp),min(checks$final_minus_min_error_pp),
                 max(checks$final_minus_min_error_pp)),
         sprintf("The final mean exceeded the minimum error on %d seeds.",
                 sum(checks$final_minus_min_error_pp>tolerance)))
if (other!="-") {
  ref <- read_scores(other)
  stopifnot(identical(as.character(s$method),as.character(ref$method)),all(s$seed==ref$seed))
  delta <- abs(as.matrix(s[cols])-as.matrix(ref[cols]))
  out <- c(out, paste("Comparison CSV",basename(other)),
           "Compared by seed and method. Timing is excluded.",
           sprintf("Equal after CSV parsing: %d / %d values.",sum(delta==0),length(delta)),
           sprintf("Within %.0e percentage points: %d / %d values.",
                   tolerance,sum(delta<=tolerance),length(delta)),
           sprintf("Largest absolute difference: %.12g percentage points.", max(delta)))
  if (any(delta>tolerance)) {
    print(s[apply(delta>tolerance,1,any),])
    stop("The results differ. Check the corresponding seed and method above.")
  }
}
cat(out,sep="\n")
print(summary_table,row.names=FALSE,digits=6)
if (!is.null(dest)) {
  if(file.exists(dest) || !dir.create(dest,recursive=TRUE)) stop("Choose a new summary directory.")
  write.csv(summary_table,file.path(dest,"summary.csv"),row.names=FALSE)
  write.csv(checks,file.path(dest,"seed_checks.csv"),row.names=FALSE)
  writeLines(out,file.path(dest,"verification.txt"))
}
