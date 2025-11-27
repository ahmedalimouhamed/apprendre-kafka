#!/bin/bash

echo "Création topic réparti sur 3 brokers..."
docker exec ex8-kafka1 kafka-topics \
    --bootstrap-server kafka1:9092 \
    --create \
    --topic cluster-topic \
    --partitions 3 \
    --replication-factor 3

echo "Description du topic"

docker exec ex8-kafka1 kafka-topics \
    --bootstrap-server kafka1:9092 \
    --describe \
    --topic cluster-topic

echo "Test terminé"