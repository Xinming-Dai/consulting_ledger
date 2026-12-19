# Plot the same 50 fitted trajectories using the two scoring rules.
# Rscript --vanilla plot.R results scoring.png
a <- commandArgs(TRUE)
stopifnot(length(a)==2L, !file.exists(a[2]))
r <- read.csv(file.path(a[1],"results.csv"))
s <- r[r$method=="stabilized",]
s <- s[order(s$seed),]
stopifnot(identical(s$seed,1:50))
best <- s$test_err_pct
last <- s$test_err_last_pct
stopifnot(all(is.finite(c(best,last))),all(last>=best))
# Coordinates use a 1050 by 535 canvas, drawn at twice the display resolution.
png(a[2],width=2100,height=1070,res=180,pointsize=12,bg="#FFFFFF")
par(mar=rep(0,4),xaxs="i",yaxs="i",family="sans")
plot.new()
plot.window(c(0,1050),c(0,535))
ink <- "#172D42"
quiet <- "#486072"
low <- "#006D71"
end <- "#A74C14"
lab <- function(x,y,label,sz=1,clr=ink,weight=1,adj=0) {
  text(x,y,label,cex=sz,col=clr,font=weight,adj=c(adj,0.5))
}
lab(34,504,"DEXTER    /    STABILIZED TRUNCATED SGD    /    50 SEEDS",0.85,low,2)
lab(33,465,"How the scoring rule changes the reported error",1.77,ink,2)
lab(34,428,"Each line connects two scores from the same training run on the same 300 evaluation examples.",1.05,quiet)
mark <- function(x,y,col,pch) points(x,y,pch=pch,cex=0.93,bg=col,col="white",lwd=1.25)
mark(42,384,low,21)
lab(58,384,"Lowest error across all bursts and chains",0.97,ink,2)
mark(460,384,end,22)
lab(477,384,"Mean error across the four chains at the final burst",0.97,ink,2)
ticks <- seq(2*floor((min(best)-0.25)/2),2*ceiling((max(last)+0.25)/2),by=2)
x <- seq(79,879,length.out=50)
y <- function(v) 92+(v-min(ticks))*246/diff(range(ticks))
for(t in ticks) {
  segments(69,y(t),888,y(t),col="#E2E9EE",lwd=1.5)
  lab(56,y(t),sprintf("%d%%",t),0.89,quiet,adj=1)
}
for(i in c(1,seq(5,50,5))) lab(x[i],64,i,0.88,quiet,adj=0.5)
lab(479,30,"Random seed",0.95,quiet,2,0.5)
segments(x,y(best),x,y(last),col="#A4BAC6",lwd=2.2)
for(k in 1:2) {
  vals <- list(best,last)[[k]]
  col <- c(low,end)[k]
  avg <- mean(vals)
  segments(69,y(avg),903,y(avg),lty="42",lwd=2,col=col)
  lab(914,y(avg)+8,sprintf("%.2f%%",avg),1.36,col,2)
  lab(915,y(avg)-14,"mean error",0.83,quiet)
  mark(x,y(vals),col,c(21,22)[k])
}
invisible(dev.off())
