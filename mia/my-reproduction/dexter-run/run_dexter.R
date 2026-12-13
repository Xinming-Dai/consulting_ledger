# Small, separate driver for the authors' Dexter example (does NOT edit authors' files).
# Usage: Rscript run_dexter.R <seed_start> <seed_end> <out_csv>
# Settings follow authors' main.R (hinge loss). Differences from main.R: paths, 'seeds' count,
# and standard SGD gets a par_list (main.R calls it without one, which would fail).
suppressMessages(library(Matrix))
args <- commandArgs(trailingOnly = TRUE)
s0 <- as.integer(args[1]); s1 <- as.integer(args[2]); out <- args[3]
here <- normalizePath(dirname(sub("--file=", "", grep("--file=", commandArgs(FALSE), value = TRUE))))
repo <- normalizePath(file.path(here, "..", "authors-code"))
load(file.path(repo, "data", "dat_dexter_scale.RData"))
d <- dat_dexter_scale
X <- d$X_train; y <- d$y_train; X_test <- d$X_valid; y_test <- d$y_valid
p <- ncol(X)

quiet <- function(expr) { invisible(capture.output(r <- force(expr))); r }
suppressMessages({
  source(file.path(repo, "lib", "standard_sgd_hinge.R"))
  source(file.path(repo, "lib", "truncated_grad_hinge.R"))
  source(file.path(here, "stsgd_algorithm_hinge.patched.R"))
})

par_sgd  <- list(n_epoch = 20, eta = 0.1)
par_tg   <- list(n_epoch = 60, K = 5, eta = 0.01, gravity = 0.001)
par_ssgd <- list(nK = 5, n_epoch = 20, beta_0 = 0.8, gamma = -9, theta = 0.02,
                 K_0 = 20, pi_0 = 0.85, n_chain = 4)

rows <- list()
for (seed in s0:s1) {
  for (m in c("sgd", "truncated_grad", "stabilized")) {
    t0 <- proc.time()[3]
    res <- tryCatch(quiet(switch(m,
      sgd = standard_sgd_hinge(X, y, X_test, y_test, seed, par_sgd),
      truncated_grad = truncated_grad_hinge(X, y, X_test, y_test, seed, par_tg),
      stabilized = stabilizedTruncatedSGD_hinge(X, y, X_test, y_test, seed, par_ssgd))),
      error = function(e) e)
    secs <- proc.time()[3] - t0
    if (inherits(res, "error")) {
      rows[[length(rows) + 1]] <- data.frame(seed, method = m, test_err_pct = NA, nonzero_pct = NA,
                                             test_err_last_pct = NA, nonzero_last_pct = NA, secs, note = conditionMessage(res))
      cat(sprintf("seed %d %-15s FAILED (%.0fs): %s\n", seed, m, secs, conditionMessage(res)))
    } else {
      last <- function(v) tail(v[!is.na(v)], 1)
      if (m == "stabilized") {
        # authors' reported rule: min over all bursts and chains (chosen using the test set)
        e <- res$test_err_final; k <- res$num_var_final
        # alternative: mean over chains at the last burst
        e2 <- mean(res$test_err[nrow(res$test_err), ]); k2 <- mean(res$num_var[nrow(res$num_var), ])
      } else {
        # authors' test_err_final indexes with sum(!is.na(.)) and can hit an NA; take the last non-NA value instead
        e <- e2 <- last(res$test_err); k <- k2 <- last(res$num_var)
      }
      rows[[length(rows) + 1]] <- data.frame(seed, method = m, test_err_pct = 100 * e, nonzero_pct = 100 * k / p,
                                             test_err_last_pct = 100 * e2, nonzero_last_pct = 100 * k2 / p, secs, note = "")
      cat(sprintf("seed %d %-15s test_err=%.2f%% nonzero=%.2f%% | last: %.2f%% %.2f%% (%.0fs)\n", seed, m,
                  100 * e, 100 * k / p, 100 * e2, 100 * k2 / p, secs))
    }
  }
}
write.csv(do.call(rbind, rows), out, row.names = FALSE)
