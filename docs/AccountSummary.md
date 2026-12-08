# AccountSummary

An account the authenticated API key can use.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_account_id** | **str** | Public key for limited access to your Account such as contact/add so you can use it safely on public websites. | [optional] 
**email** | **str** | Proper email address. | [optional] 
**is_subaccount** | **bool** | True, if this Account is a Sub-Account. Otherwise, false | [optional] 
**is_current_account** | **bool** |  | [optional] 

## Example

```python
from ElasticEmail.models.account_summary import AccountSummary

# TODO update the JSON string below
json = "{}"
# create an instance of AccountSummary from a JSON string
account_summary_instance = AccountSummary.from_json(json)
# print the JSON string representation of the object
print(AccountSummary.to_json())

# convert the object into a dict
account_summary_dict = account_summary_instance.to_dict()
# create an instance of AccountSummary from a dict
account_summary_from_dict = AccountSummary.from_dict(account_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


