# Create Docker
docker run -p 8983:8983 --name meic_solr -v ${PWD}:/data -d solr:9  

# Create Collection(core)
docker exec meic_solr bin/solr create -c courses  

# Add Schema
docker exec meic_solr curl -X POST -H 'Content-type:application/json' --data-binary "@/data/simple_schema.json" http://localhost:8983/solr/courses/schema

# Populate Collection
docker exec meic_solr bin/post -c courses /data/meic_courses.json     

# Delete Collection
docker exec meic_solr bin/solr delete -c courses   

# Get Field Informations
docker exec meic_solr curl -X GET http://localhost:8983/solr/courses/schema/fields/title
docker exec meic_solr curl -X GET http://localhost:8983/solr/courses/schema/fieldtypes/courseTitle