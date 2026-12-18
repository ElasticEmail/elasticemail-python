# CampaignOptions

Scheduling, tracking and split-test options for a campaign.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**delivery_optimization** | [**CampaignDeliveryOptimization**](CampaignDeliveryOptimization.md) |  | [optional] 
**track_opens** | **bool** | Whether open tracking is enabled. Null uses the account default. | [optional] 
**track_clicks** | **bool** | Whether click tracking is enabled. Null uses the account default. | [optional] 
**schedule_for** | **datetime** | UTC date and time to send this campaign, when scheduled. | [optional] 
**trigger_frequency** | **float** | Minutes between recurring sends. Defaults to 0 when omitted. | [optional] 
**trigger_count** | **int** | Number of recurring sends. Defaults to 1 when omitted. | [optional] 
**split_options** | [**CampaignSplitOptions**](CampaignSplitOptions.md) |  | [optional] 
**send_at_local_time** | **bool** | Whether each recipient receives the email at its local time. | [optional] 

## Example

```python
from ElasticEmail.models.campaign_options import CampaignOptions

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignOptions from a JSON string
campaign_options_instance = CampaignOptions.from_json(json)
# print the JSON string representation of the object
print(CampaignOptions.to_json())

# convert the object into a dict
campaign_options_dict = campaign_options_instance.to_dict()
# create an instance of CampaignOptions from a dict
campaign_options_from_dict = CampaignOptions.from_dict(campaign_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


