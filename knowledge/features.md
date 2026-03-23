# FEATURE DEFINITIONS

The features collected by the system are evaluated as follows:

- `distance_actual_vs_estimated_ratio`: The ratio of actual distance to estimated distance. If it is > 1.3, it suggests the driver might be intentionally taking a longer route to overcharge for distance.
- `duration_mins`: Trip duration in minutes. Completed trips taking < 2 minutes have a very high risk of being fake (Ghost ride).
- `promo_value_ratio`: The ratio of promotional discount to the total fare. A ratio > 0.8 (80% discount) strongly incentivizes fraudsters to abuse promotions.
- `driver_customer_distance_at_booking_meters`: The exact distance between the driver and customer at the moment the "Book" button is pressed. If <= 100m, there is a high chance the driver and customer are intentionally trying to match with each other.
- `ip_address_match`: (True/False) Do the driver and customer share the same IP address? If True, there is a 99% chance they are colluding to create fake trips.
- `unpaid_rides_driver`: Number of previous unpaid rides associated with this driver. An unusually high number might indicate an organized scheme to create expensive trips and evade payment.
- `trip_distance_km`: Total distance of the trip. If this distance is extremely long (e.g., > 100km), it might indicate an Account Takeover, as scammers take advantage of the victim's saved credit cards to travel far at a relatively cheaper per-km cost, or it might be related to Scenario 4.
- `driver_customer_pairing_count`: The historical number of times this specific driver and customer have been matched together. Frequent matching indicates likely collusion to abuse promotions or complete trip quotas.
- `payment_method`: Method of payment (e.g., Prepaid, Postpaid, Cash). Postpaid or cash payments used for suspiciously long trips can indicate an intent to flee and abandon the account without paying.