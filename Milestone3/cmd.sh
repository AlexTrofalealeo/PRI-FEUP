cat meic_courses.json | python get_embeddings.py > semantic_courses.json

# Start Solr server with the current folder mapped to the container (at /data) and pre-create a core.
docker run -p 8983:8983 --name meic_solr_m3 -v ${PWD}:/data -d solr:9.4 solr-precreate semantic_courses

# Add the schema defined at semantic_schema.json
docker exec meic_solr_m3 curl -X POST -H 'Content-type:application/json' \
--data-binary "@/data/semantic_schema.json" \
http://localhost:8983/solr/semantic_courses/schema

# Index the JSON documents.
docker exec meic_solr_m3 curl -X POST -H 'Content-type:application/json' \
--data-binary "@/data/semantic_courses.json" \
http://localhost:8983/solr/semantic_courses/update?commit=true

# Query
python ./query_embedding.py
