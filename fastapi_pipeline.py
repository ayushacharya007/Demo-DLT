import dlt
from dlt.sources.rest_api import rest_api_source

import os
from dotenv import load_dotenv

load_dotenv()

source = rest_api_source(
  {
    "client": {
      "base_url": os.environ["BASE_URL"],
    },
    "resource_defaults":{
     "endpoint": {
       "params": {
          "username": os.environ["username"],
          "password": os.environ["password"],
        }, 
       "paginator": {
         "type": "single_page"
       }
      },
      "write_disposition": {
        "disposition": "merge",
        "strategy": "upsert"
      }
    },
    "resources": [
      {
        "name": "users",
        "endpoint": {
          "path": "users",
          "params":{
            "size": 100
          },
          "paginator": {
            "type": "page_number",
            "base_page": 1
          }
        },
        "write_disposition": {
          "disposition": "merge",
          "strategy": "scd2",
          "validity_column_names": ["valid_from", "valid_to"],
        },
        "primary_key": "user_id"
      },
      {
        "name": "usages",
        "endpoint": {
          "path": "usages",
          "params":{
            "size": 100
          },
          "paginator": {
            "type": "page_number",
            "base_page": 1
          }
        },
        "primary_key": "usage_id"
      },
      {
        "name": "subscriptions",
        "endpoint": {
          "path": "subscriptions",
          "params":{
            "size": 100
          },
          "paginator": {
            "type": "page_number",
            "base_page": 1
          }
        },
        "write_disposition": {
          "disposition": "merge",
          "strategy": "scd2",
          "validity_column_names": ["valid_from", "valid_to"]
        },
        "primary_key": "subscription_id"
      },
      {
        "name": "plans",
        "endpoint": {
          "path": "plans"
        },
        "primary_key": "plan_id"
      },
      {
        "name": "features",
        "endpoint": {
          "path": "plan-features"
        },
        "primary_key": "feature_id"
      },
      {
        "name": "regions",
        "endpoint": {
          "path": "regions"
        },
        "primary_key": "region_id"
      },
      {
        "name": "referrals",
        "endpoint": {
          "path": "referral-sources"
        },
        "primary_key": "referral_source_id"
      },
      {
        "name": "payment_methods",
        "endpoint": {
          "path": "payment-methods"
        },
        "write_disposition": {
          "disposition": "merge",
          "strategy": "upsert"
        },
        "primary_key": "payment_method_id"
      }
    ]
  },
  schema_contract={
    "tables": "evolve",
    "columns": "evolve",
    "data_type": "evolve"
  }
)

pipeline = dlt.pipeline(
  pipeline_name="test_api_pipeline",
  destination="duckdb",
  dataset_name="api_data"
)
from datetime import datetime

start_time = datetime.now()
info = pipeline.run(source)
end_time = datetime.now()
print(f"Execution time: {(end_time - start_time).total_seconds():.2f} seconds")
print(info)