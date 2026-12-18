# StatisticsSummary

Delivery and engagement totals for a period or a single sending channel.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**recipients** | **int** | Total recipients across email and SMS sends. | 
**email_total** | **int** | Total email recipients. | 
**sms_total** | **int** | Total SMS recipients. | 
**delivered** | **int** | Recipients whose messages were delivered. | 
**bounced** | **int** | Recipients whose messages bounced, excluding messages not delivered or manually cancelled. | 
**in_progress** | **int** | Recipients with messages still being processed. | 
**opened** | **int** | Messages opened by their recipients. | 
**clicked** | **int** | Messages with at least one tracked link click. | 
**unsubscribed** | **int** | Recipients who unsubscribed. | 
**complaints** | **int** | Messages reported as spam or abuse. | 
**inbound** | **int** | Inbound messages received by the account. | 
**manual_cancel** | **int** | Messages manually cancelled before delivery. | 
**not_delivered** | **int** | Messages not delivered for reasons other than a bounce. | 

## Example

```python
from ElasticEmail.models.statistics_summary import StatisticsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of StatisticsSummary from a JSON string
statistics_summary_instance = StatisticsSummary.from_json(json)
# print the JSON string representation of the object
print(StatisticsSummary.to_json())

# convert the object into a dict
statistics_summary_dict = statistics_summary_instance.to_dict()
# create an instance of StatisticsSummary from a dict
statistics_summary_from_dict = StatisticsSummary.from_dict(statistics_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


