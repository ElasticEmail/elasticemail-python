# EmailSettingsChanges

Email settings to change. Omitted or null values retain their current values.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**requires_email_credits** | **bool** | Whether the subaccount requires email credits to send. | [optional] 
**monthly_refill_credits** | **int** | Credits refilled each month. | [optional] 
**daily_send_limit** | **int** | Maximum messages sent per day. | [optional] 
**email_size_limit** | **int** | Maximum email size in megabytes, from 1 to the parent&#39;s limit; an existing value may be retained. | [optional] 
**max_contacts** | **int** | Maximum contacts, or zero to use the parent&#39;s limit. | [optional] 
**enable_private_ip_purchase** | **bool** | Whether the subaccount may purchase a private IP. | [optional] 
**pool_name** | **str** | The sending pool name. | [optional] 
**valid_sender_domain_only** | **bool** | Whether sending requires a verified sender domain. | [optional] 

## Example

```python
from ElasticEmail.models.email_settings_changes import EmailSettingsChanges

# TODO update the JSON string below
json = "{}"
# create an instance of EmailSettingsChanges from a JSON string
email_settings_changes_instance = EmailSettingsChanges.from_json(json)
# print the JSON string representation of the object
print(EmailSettingsChanges.to_json())

# convert the object into a dict
email_settings_changes_dict = email_settings_changes_instance.to_dict()
# create an instance of EmailSettingsChanges from a dict
email_settings_changes_from_dict = EmailSettingsChanges.from_dict(email_settings_changes_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


