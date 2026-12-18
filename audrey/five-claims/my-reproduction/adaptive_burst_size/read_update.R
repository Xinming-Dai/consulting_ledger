# Only for the two source files inspected at c80b634. The Python caller checks
# their SHA-256 values before running this helper. No edits to the R functions.
args <- commandArgs(trailingOnly = TRUE)
repo <- args[1]
mode <- args[2]
stopifnot(mode %in% c("train", "update"))

# Find the original assignments in each function by name, excluding nested functions.
assignments <- function(expr, name) {
  if (!is.call(expr) || identical(expr[[1]], as.name("function"))) return(list())
  if (identical(expr[[1]], as.name("<-")) && identical(expr[[2]], as.name(name))) {
    return(list(expr))
  }
  nodes <- list()
  for (i in seq_along(expr)[-1]) nodes <- c(nodes, assignments(expr[[i]], name))
  nodes
}

read_count <- function(trainer) {
  sets <- assignments(body(trainer), "K")
  constants <- assignments(body(trainer), "Theta")
  stopifnot(length(sets) == 2L, length(constants) == 1L,
            identical(sets[[1]][[3]], as.name("K_0")),
            setequal(all.vars(sets[[2]][[3]]), c("p", "K_0", "Theta", "d_var")))
  state <- new.env(parent = baseenv())
  state$K_0 <- as.numeric(args[3])
  state$alpha <- as.numeric(args[4]) # unused by the original assignment
  state$d_var <- as.numeric(args[5])
  # p is ncol(X) in the authors' function. Only the separate checks supply it.
  if (length(args) == 6L) state$p <- as.numeric(args[6])
  eval(constants[[1]], envir = state)
  eval(sets[[2]], envir = state)
  state$K
}

try_training <- function(trainer) {
  # A separate check that calls each unmodified training function on a small
  # deterministic matrix. Never use this fixture to fill the frozen cases.
  X <- matrix(rep(1:4, each = 12), nrow = 12)
  y <- rep(1, 12)
  params <- list(nK=1, n_epoch=1, beta_0=0.5, gamma=-9,
                 K_0=10, pi_0=0.85, n_chain=1)
  out <- trainer(X, y, X, y, 1, params)
  paste("Returned fields", paste(names(out), collapse=", "))
}

for (loss in c("hinge", "logistic")) {
  env <- new.env()
  sys.source(file.path(repo, "lib", paste0("stsgd_algorithm_",loss,".R")), envir=env)
  trainer <- get(paste0("stabilizedTruncatedSGD_",loss), envir=env)
  answer <- tryCatch(
    if (mode == "train") try_training(trainer) else read_count(trainer),
    error = function(err) {
      msg <- conditionMessage(err)
      if (mode == "train") msg <- paste(msg, "at", deparse(conditionCall(err)))
      paste("ERROR", msg)
    }
  )
  cat(loss, answer, sep="\t")
  cat("\n")
}
