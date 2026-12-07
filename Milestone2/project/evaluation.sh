python ./scripts/query_solr.py --query queries/queries.txt --params queries/params.json --uri http://localhost:8983/solr --boosted_collection boosted --simple_collection simple

python ./scripts/qrels2trec.py

python ./scripts/trec_eval.py --query_count 5

python ./scripts/plot_pr.py --query_count 5