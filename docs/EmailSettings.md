# EmailSettings

Email settings for a subaccount.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**requires_email_credits** | **bool** | Whether the subaccount requires email credits to send. | 
**monthly_refill_credits** | **int** | Credits refilled each month. | 
**daily_send_limit** | **int** | Maximum messages sent per day. | 
**email_size_limit** | **int** | Maximum email size in megabytes. | 
**max_contacts** | **int** | Maximum contacts, or zero to use the parent&#39;s limit. | 
**enable_private_ip_purchase** | **bool** | Whether the subaccount may purchase a private IP. | 
**pool_name** | **str** | The sending pool name. | 
**valid_sender_domain_only** | **bool** | Whether sending requires a verified sender domain. | [optional] 

## Example

```python
from ElasticEmail.models.email_settings import EmailSettings

# TODO update the JSON string below
json = "{}"
# create an instance of EmailSettings from a JSON string
email_settings_instance = EmailSettings.from_json(json)
# print the JSON string representation of the object
print(EmailSettings.to_json())

# convert the object into a dict
email_settings_dict = email_settings_instance.to_dict()
# create an instance of EmailSettings from a dict
email_settings_from_dict = EmailSettings.from_dict(email_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


