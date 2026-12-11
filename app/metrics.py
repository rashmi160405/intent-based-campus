from prometheus_client import Counter

intent_requests = Counter(
    "intent_requests_total",
    "Total number of network intent requests"
)

intent_success = Counter(
    "intent_success_total",
    "Total number of successfully processed intents"
)

intent_failure = Counter(
    "intent_failure_total",
    "Total number of failed intents"
)

verification_success = Counter(
    "verification_success_total",
    "Total number of successful configuration verifications"
)