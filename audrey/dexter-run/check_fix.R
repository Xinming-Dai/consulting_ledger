# Exercise the release's failing line and the one-line replacement on a small input.
# Rscript --vanilla check_fix.R /path/to/authors-code
args <- commandArgs(TRUE)
here <- dirname(normalizePath(sub("^--file=", "", grep("^--file=", commandArgs(), value=TRUE))))
dir <- if(length(args)) args[1] else file.path(here, "../../mia/my-reproduction/authors-code")
path <- file.path(dir,"lib","stsgd_algorithm_hinge.R")
line <- readLines(path,warn=FALSE)
check <- if (nzchar(Sys.which("shasum"))) "shasum" else "sha256sum"
flags <- if(check=="shasum") c("-a","256") else character()
hash <- system2(check,c(flags,shQuote(normalizePath(path))),stdout=TRUE)
stopifnot(startsWith(hash,"b10b92becf6063129cbbb2fa165ace408b909ce02f2b586f88fe5e63440556e5"),
          trimws(line[160])=="v_trunc <- as.vector(trunc$v_new)")
e <- new.env()
sys.source(path,envir=e)
e$trunc <- e$soft_truncate_operator(c(3,1,-2,-1),0.5)
cat("Helper output for (3, 1, -2, -1) at 0.5:",e$trunc,"\n")
stopifnot(is.numeric(e$trunc),identical(e$trunc,c(1.5,0,-0.5,0)))
failure <- tryCatch({eval(parse(text=line[160]),envir=e);NULL},error=conditionMessage)
stopifnot(!is.null(failure))
cat("Original line 160:",trimws(line[160]),"\nError:",failure,"\n")
replacement <- sub("trunc$v_new","trunc",line[160],fixed=TRUE)
eval(parse(text=replacement),envir=e)
stopifnot(identical(e$v_trunc,e$trunc))
cat("Replacement:",trimws(replacement),"\nVerified identical values:",e$v_trunc,"\n")
