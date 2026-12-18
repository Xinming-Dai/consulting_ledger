# The Python caller verifies source checksums before this file reads the two
# original R files. Rscript --vanilla runs this helper without startup files.
args <- commandArgs(trailingOnly=TRUE)
repo <- args[1]
task <- args[2]
num <- function(i) as.numeric(strsplit(args[i+2], ",", fixed=TRUE)[[1]])

# Find an actual assignment in the parsed R body. Do not descend into nested
# functions that have their own local variables.
find_assignments <- function(x, key) {
  if (!is.call(x) || identical(x[[1]], as.name("function"))) return(list())
  if (identical(x[[1]], as.name("<-")) && identical(x[[2]], as.name(key)))
    return(list(x))
  out <- list()
  for (i in seq_along(x)[-1]) out <- c(out, find_assignments(x[[i]], key))
  out
}

assignment <- function(f, key) {
  found <- find_assignments(body(f), key)
  stopifnot(length(found) == 1L)
  found[[1]]
}

# Convert supplied amounts into probability arguments on the original weights.
# R's default type 7 quantile interpolates between neighboring ordered values.
# https://stat.ethz.ch/R-manual/R-devel/library/stats/html/quantile.html
to_rate <- function(v, g) {
  x <- sort(abs(v))
  if (any(g < min(x) | g > max(x))) stop("Amount outside the range of absolute weights")
  if (all(g == g[1])) g <- g[1]
  vapply(g, function(a) {
    if (x[1] == x[length(x)]) return(0)
    i <- max(which(x <= a))
    if (x[i] == a) return((i-1)/(length(x)-1))
    (i-1 + (a-x[i])/(x[i+1]-x[i]))/(length(x)-1)
  }, numeric(1))
}

# Retrieve the actual assigned threshold and verify that executing the
# original arithmetic on it agrees with a full, unmodified function call.
threshold <- function(f, v, rej_rate) {
  p <- length(v)
  eval(assignment(f, "a"))
  eval(assignment(f, "v_new"))
  stopifnot(identical(as.numeric(v_new), as.numeric(f(v, rej_rate))))
  as.numeric(a)
}

run_one <- function(loss) {
  e <- new.env()
  sys.source(file.path(repo,"lib",paste0("stsgd_algorithm_",loss,".R")), envir=e)
  soft <- e$soft_truncate_operator
  if (task == "soft" || task == "isolated") {
    v <- num(1)
    p <- length(v)
    a <- num(2)
    if (task == "isolated") {
      # Supplemental test only. Supply the amounts directly to the last step.
      eval(assignment(soft, "v_new"))
      return(v_new)
    }
    prob <- to_rate(v,a)
    actual <- threshold(soft,v,prob)
    stopifnot(length(actual) %in% c(1L,p), all(abs(actual-a) <= 1e-14))
    return(soft(v,prob))
  }
  if (task == "schedule")
    return(e$anneal_beta(d=num(1),p=num(2),beta_0=num(3),gamma=num(4)))
  if (task == "threshold")
    return(threshold(soft,num(1),num(2)))
  if (task == "rejection_fraction") {
    trainer <- get(paste0("stabilizedTruncatedSGD_",loss),envir=e)
    b_rej <- num(1)
    nK <- 1
    n_chain <- 1
    K <- num(2)
    eval(assignment(trainer,"p_rej"))
    return(p_rej)
  }
  stop("Unknown task")
}

for (loss in c("hinge","logistic")) {
  result <- as.numeric(run_one(loss))
  cat(loss, paste(sprintf("%.17g",result),collapse=","),sep="\t")
  cat("\n")
}
