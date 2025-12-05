import dlt

# sample data
data = [
  {
    "name": "stewart",
    "university": "mudroch",
    "courseDeatils": [
      {"subject": "Gen AI", "time": "12-2", "prof": "dr prashant", "occurence":"twice a week"},
      {"subject": "DSA", "time": "2-4", "prof": "john", "occurence": "daily"},
      {"subject": "Maths", "time": "4-5", "prof": "john"}
    ]
  }
]

pipeline = dlt.pipeline(
  pipeline_name="demo_dlt_pipeline",
  destination="duckdb",
  dataset_name="demo_data",
  full_refresh=True
)

info = pipeline.run(
  data, 
  table_name="demo_table",
  write_disposition="append",
  schema_contract={
    "tables":"evolve",
    "columns": "evolve",
    "data_type": "evolve"
  }
)
print(info)
