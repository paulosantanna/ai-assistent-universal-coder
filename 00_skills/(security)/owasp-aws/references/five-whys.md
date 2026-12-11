# Five whys for an AWS mapping

1. Which OWASP id failed, and which exported statement or finding id shows it?
2. Why was the star allow, the public CIDR or the image finding introduced?
3. Why did the template or the generated policy start from that statement?
4. Why did Config, Security Hub or the pipeline not block it before it attached?
5. Why will the next stack copy the same statement?

A09 is a separate question: where are the logs, how long are they kept, and who can delete them? Do not answer A09 with "Security Hub is enabled".
