set.seed(42)
N <- 50
USUBJID <- sprintf("SUBJ%03d", 1:N)
AGE <- sample(18:85, N, replace=TRUE)
SEX <- sample(c("M","F"), N, replace=TRUE)
COUNTRY <- sample(c("USA","CAN","DEU","UK"), N, replace=TRUE)
dm <- data.frame(USUBJID, AGE, SEX, COUNTRY)
write.csv(dm, "outputs/dm_r.csv", row.names=FALSE)
cat("✅ R wrote outputs/dm_r.csv\n")
