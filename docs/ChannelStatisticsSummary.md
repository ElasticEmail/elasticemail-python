# ChannelStatisticsSummary

Delivery and engagement totals available for one named channel or campaign.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**channel_name** | **str** | Name of the channel or campaign these totals describe. | 
**recipients** | **int** | Total email recipients. | 
**email_total** | **int** | Total email recipients. | 
**delivered** | **int** | Recipients whose messages were delivered. | 
**bounced** | **int** | Recipients whose messages bounced. | 
**opened** | **int** | Messages opened by their recipients. | 
**clicked** | **int** | Messages with at least one tracked link click. | 
**unsubscribed** | **int** | Recipients who unsubscribed. | 
**complaints** | **int** | Messages reported as spam or abuse. | 

## Example

```python
from ElasticEmail.models.channel_statistics_summary import ChannelStatisticsSummary

# TODO update the JSON string below
json = "{}"
# create an instance of ChannelStatisticsSummary from a JSON string
channel_statistics_summary_instance = ChannelStatisticsSummary.from_json(json)
# print the JSON string representation of the object
print(ChannelStatisticsSummary.to_json())

# convert the object into a dict
channel_statistics_summary_dict = channel_statistics_summary_instance.to_dict()
# create an instance of ChannelStatisticsSummary from a dict
channel_statistics_summary_from_dict = ChannelStatisticsSummary.from_dict(channel_statistics_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


