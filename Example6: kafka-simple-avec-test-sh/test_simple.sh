#!/bin/bash

echo "Création topic test..."

docker exec ex6-kafka kafka-topics --bootstrap-server localhost:9092 --create --topic test --partitions 1 --replication-factor 1

echo "Liste des topics..."
docker exec ex6-kafka kafka-topics --bootstrap-server localhost:9092 --list

echo "test terminé"