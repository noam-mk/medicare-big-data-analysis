TOP_STATES_QUERY = """
SELECT
  provider_state,
  AVG(average_medicare_payments) AS avg_payment
FROM `bigquery-public-data.cms_medicare.inpatient_charges_2015`
GROUP BY provider_state
ORDER BY avg_payment DESC
LIMIT 10
"""
