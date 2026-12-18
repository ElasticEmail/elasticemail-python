# CampaignRecipients

A set of list and segment names that selects campaign recipients.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**list_names** | **List[str]** | Names of account lists to include or exclude. | [optional] 
**segment_names** | **List[str]** | Names of account segments to include or exclude. All Contacts selects every contact. | [optional] 

## Example

```python
from ElasticEmail.models.campaign_recipients import CampaignRecipients

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignRecipients from a JSON string
campaign_recipients_instance = CampaignRecipients.from_json(json)
# print the JSON string representation of the object
print(CampaignRecipients.to_json())

# convert the object into a dict
campaign_recipients_dict = campaign_recipients_instance.to_dict()
# create an instance of CampaignRecipients from a dict
campaign_recipients_from_dict = CampaignRecipients.from_dict(campaign_recipients_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


