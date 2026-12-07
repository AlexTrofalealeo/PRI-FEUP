python ./scripts/query_solr.py --query config/query_sys1.json --uri http://localhost:8983/solr --collection courses | python ./scripts/solr2trec.py | Out-File -FilePath results_sys1_trec.txt -Encoding utf8

cat config/qrels.txt | python ./scripts/qrels2trec.py | Out-File -FilePath qrels_trec.txt -Encoding utf8

wsl trec_eval qrels_trec.txt results_sys1_trec.txt

cat results_sys1_trec.txt | python ./scripts/plot_pr.py --qrels qrels_trec.txt --output prec_rec_sys1.png