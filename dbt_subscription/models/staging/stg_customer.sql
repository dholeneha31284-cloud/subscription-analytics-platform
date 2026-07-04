select *
from {{ source('raw', 'DIM_CUSTOMER') }}