# Re-run the Dexter hinge-loss experiment from the released source and data.
# Rscript --vanilla run_dexter.R [authors-code] [new_dir] [first] [last] [workers]
# No archived CSV, preceding run or model fit is read here.
suppressPackageStartupMessages(library(Matrix))
if (.Platform$OS.type == "windows") stop("Use Linux, macOS or WSL for the four-chain R code.")
args <- commandArgs(TRUE)
if (length(args) > 5L) stop("See the usage at the top of this script.")
here <- dirname(normalizePath(sub("^--file=", "", grep("^--file=", commandArgs(), value=TRUE))))
arg <- function(i, default) if (length(args) >= i) args[i] else default
src <- arg(1L, file.path(here, "../../mia/my-reproduction/authors-code"))
dest <- arg(2L, "rerun")
ints <- as.numeric(c(arg(3L,1), arg(4L,50), arg(5L,1)))
stopifnot(all(is.finite(ints)), all(ints==floor(ints)), ints[1]>=1,
          ints[2]<=50, ints[1]<=ints[2], ints[3] %in% 1:2)
seeds <- seq.int(ints[1], ints[2])
workers <- min(length(seeds), as.integer(ints[3]))
if (file.exists(dest)) stop("Choose a new output directory. Existing results are protected.")
manifest <- read.table(file.path(here, "inputs.sha256"), col.names=c("sha256","file"),
                       colClasses="character")
inputs <- file.path(src, manifest$file)
if (!all(file.exists(inputs))) stop("Missing source or data. See README.md for the submodule and standalone options.")
sha256 <- function(path) {
  cmd <- if (nzchar(Sys.which("shasum"))) "shasum" else "sha256sum"
  flags <- if (cmd=="shasum") c("-a","256") else character()
  value <- system2(cmd, c(flags,shQuote(normalizePath(path))), stdout=TRUE)
  strsplit(value[1], "[[:space:]]+")[[1]][1]
}
if (!identical(unname(vapply(inputs,sha256,character(1))), manifest$sha256))
  stop("Input hash mismatch. Use the specified c80b634 release.")
# The only algorithm-source change is made in memory, after file checks.
authors <- new.env(parent = globalenv())
for (i in 1:2) sys.source(inputs[i], envir=authors)
hinge <- readLines(inputs[3], warn=FALSE)
stopifnot(trimws(hinge[160]) == "v_trunc <- as.vector(trunc$v_new)")
hinge[160] <- sub("trunc$v_new", "trunc", hinge[160], fixed=TRUE)
eval(parse(text=hinge), envir=authors)
data_env <- new.env()
stopifnot(identical(load(inputs[4], envir=data_env), "dat_dexter_scale"))
d <- data_env$dat_dexter_scale
p <- ncol(d$X_train)
stopifnot(p==7751, nrow(d$X_train)==300, nrow(d$X_valid)==300,
          ncol(d$X_valid)==p, all(table(d$y_train)==150), all(table(d$y_valid)==150))
RNGkind("Mersenne-Twister", "Inversion", "Rejection")
# Match the parameters used in the comparison run. The release ignores theta.
settings <- list(sgd=list(n_epoch=20, eta=0.1),
                 truncated_grad=list(n_epoch=60, K=5, eta=0.01, gravity=0.001),
                 stabilized=list(nK=5, n_epoch=20, beta_0=0.8, gamma=-9,
                                 theta=0.02, K_0=20, pi_0=0.85, n_chain=4))
models <- list(sgd=authors$standard_sgd_hinge,
               truncated_grad=authors$truncated_grad_hinge,
               stabilized=authors$stabilizedTruncatedSGD_hinge)
if (!dir.create(dest,recursive=TRUE)) stop("Cannot create output directory.")
utc <- function() format(Sys.time(), tz="UTC", usetz=TRUE)
started <- utc()
writeLines(c(paste("Started",started),
             "Authors' commit c80b634f695a6915f06b7ba254e7fcb1a093407d",
             "Input verification passed for all four SHA-256 digests.",
             paste("run_dexter.R SHA-256",sha256(file.path(here,"run_dexter.R"))),
             "Applied stsgd_algorithm_hinge.R line 160 repair in memory.",
             sprintf("Seeds %d through %d, %d outer workers",min(seeds),max(seeds),workers),
             sprintf("X_train %d x %d, X_valid %d x %d",nrow(d$X_train),p,nrow(d$X_valid),p),
             "Labels -1 and +1, 150 each in both splits.",
             paste("Random generation",paste(RNGkind(), collapse=", ")),
             capture.output(dput(settings)), capture.output(sessionInfo())),
           file.path(dest,"environment.txt"))
last_value <- function(x) tail(x[!is.na(x)], 1L)
run_seed <- function(seed) {
  rows <- list()
  for (method in names(models)) {
    clock <- proc.time()[["elapsed"]]
    # Suppress the authors' repetitive progress output. Errors stop the run.
    invisible(capture.output(fit <- models[[method]](d$X_train,d$y_train,d$X_valid,
                                                      d$y_valid, seed, settings[[method]])))
    elapsed <- proc.time()[["elapsed"]] - clock
    if (method=="stabilized") {
      err <- fit$test_err
      nz <- fit$num_var
      stopifnot(is.matrix(err), ncol(err)==4, identical(dim(err),dim(nz)),
                all(is.finite(err)), all(is.finite(nz)), min(err)==fit$test_err_final,
                min(nz)==fit$num_var_final)
      # The two minima may occur at different bursts or chains.
      e <- fit$test_err_final
      k <- fit$num_var_final
      e_last <- mean(err[nrow(err),])
      k_last <- mean(nz[nrow(nz),])
      track <- data.frame(seed=seed, burst=as.vector(row(err)), chain=as.vector(col(err)),
                          errors=as.integer(round(as.vector(err)*nrow(d$X_valid))),
                          nonzero=as.integer(as.vector(nz)))
      stopifnot(max(abs(track$errors/nrow(d$X_valid)-as.vector(err)))<1e-12)
    } else {
      # The truncated-gradient traces have gaps when no weight was updated.
      e <- e_last <- last_value(fit$test_err)
      k <- k_last <- last_value(fit$num_var)
      stopifnot(k==sum(fit$w!=0), abs(e-mean((d$X_valid %*% fit$w)*d$y_valid<=0))<1e-12)
    }
    vals <- c(e,k/p,e_last,k_last/p)
    stopifnot(length(vals)==4L, all(is.finite(vals)), all(vals>=0), all(vals<=1))
    rows[[method]] <- data.frame(seed=seed,method=method,test_err_pct=100*e,
                                nonzero_pct=100*k/p,test_err_last_pct=100*e_last,
                                nonzero_last_pct=100*k_last/p,secs=elapsed,note="")
    cat(sprintf("Seed %02d  %-15s  error %6.2f%%  nonzero %6.2f%%  final error %6.2f%%  %.3f s\n",
                seed,method,100*e,100*k/p,100*e_last,elapsed))
    flush(stdout())
  }
  list(scores=do.call(rbind,rows),track=track)
}
cat("Started",started,"\n")
# Each author function sets its own seed. Work is distributed only across seeds.
runs <- parallel::mclapply(seeds,run_seed,mc.cores=workers,mc.set.seed=FALSE,
                           mc.preschedule=TRUE,mc.allow.recursive=TRUE)
if (!all(vapply(runs,function(x) is.list(x) && !is.null(x$scores),logical(1))))
  stop("A seed failed. The output directory does not contain a complete experiment.")
scores <- do.call(rbind,lapply(runs,"[[","scores"))
trace <- do.call(rbind,lapply(runs,"[[","track"))
stopifnot(nrow(scores)==3L*length(seeds),all(table(scores$seed,scores$method)==1))
write.csv(scores,file.path(dest,"results.csv"),row.names=FALSE)
write.csv(trace,file.path(dest,"stabilized_checkpoints.csv"),row.names=FALSE)
cat("Finished",utc(),"-",nrow(scores),"fits and",nrow(trace),"stabilized checkpoints.\n")
