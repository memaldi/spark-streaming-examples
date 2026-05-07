'''
docker build -t spark-examples .

docker network create spark-streaming-examples
docker run -ti --rm --network spark-streaming-examples --name nc busybox nc -lvp 9999
docker run --rm --network spark-streaming-examples spark-examples <filename.py>
'''
