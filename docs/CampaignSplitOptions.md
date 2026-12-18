# CampaignSplitOptions

Settings that select the winner of a split campaign.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**optimize_for** | [**CampaignSplitOptimization**](CampaignSplitOptimization.md) |  | [optional] 
**optimize_period_minutes** | **int** | Minutes to measure variants before choosing the winner. | [optional] 

## Example

```python
from ElasticEmail.models.campaign_split_options import CampaignSplitOptions

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignSplitOptions from a JSON string
campaign_split_options_instance = CampaignSplitOptions.from_json(json)
# print the JSON string representation of the object
print(CampaignSplitOptions.to_json())

# convert the object into a dict
campaign_split_options_dict = campaign_split_options_instance.to_dict()
# create an instance of CampaignSplitOptions from a dict
campaign_split_options_from_dict = CampaignSplitOptions.from_dict(campaign_split_options_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


