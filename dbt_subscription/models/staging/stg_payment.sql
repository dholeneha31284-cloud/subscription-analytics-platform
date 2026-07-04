select *
from {{ source('raw', 'FACT_PAYMENT') }}