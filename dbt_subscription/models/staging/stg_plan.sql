select *
from {{ source('raw', 'DIM_PLAN') }}