#!/bin/bash

echo "Test depis docker (interne) -> kafka:9092"
docker exec ex7-kafka kafka-topics --bootstrap-server kafka:9092 --create --topic test1 --partitions 1 --replication-factor 1

echo "test depuis Host (externe) -> localhost:9192"
kafka-topics --bootstrap-server localhost:9192 --list

echo "test terminé"