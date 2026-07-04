select
    count(*) as total_subscriptions
from {{ ref('fact_subscription') }}