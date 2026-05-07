FROM spark:4.1.1

ADD *.py /opt/spark/work-dir

ENTRYPOINT ["/opt/spark/bin/spark-submit"]
