url="10.0.0.248"

docker build -t check_disponibilidade -f Dockerfile_checkdisponibilidade .

docker run --rm -ti -e URL=$url check_disponibilidade
