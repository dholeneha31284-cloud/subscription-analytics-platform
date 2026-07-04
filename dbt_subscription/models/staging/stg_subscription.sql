select *
from {{ source('raw', 'FACT_SUBSCRIPTION') }}