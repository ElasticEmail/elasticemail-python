# ElasticEmail.ListsApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**lists_by_listname_contacts_all_post**](ListsApi.md#lists_by_listname_contacts_all_post) | **POST** /lists/{listName}/contacts/all | Add All Contacts to List
[**lists_by_listname_contacts_by_rule_post**](ListsApi.md#lists_by_listname_contacts_by_rule_post) | **POST** /lists/{listName}/contacts/by-rule | Add Contacts to List by Rule
[**lists_by_listname_contacts_get**](ListsApi.md#lists_by_listname_contacts_get) | **GET** /lists/{listName}/contacts | List Contacts in List
[**lists_by_listname_contacts_post**](ListsApi.md#lists_by_listname_contacts_post) | **POST** /lists/{listName}/contacts | Add Contacts to List
[**lists_by_listname_contacts_remove_all_post**](ListsApi.md#lists_by_listname_contacts_remove_all_post) | **POST** /lists/{listName}/contacts/remove/all | Remove All Contacts from List
[**lists_by_listname_contacts_remove_by_rule_post**](ListsApi.md#lists_by_listname_contacts_remove_by_rule_post) | **POST** /lists/{listName}/contacts/remove/by-rule | Remove Contacts from List by Rule
[**lists_by_listname_contacts_remove_post**](ListsApi.md#lists_by_listname_contacts_remove_post) | **POST** /lists/{listName}/contacts/remove | Remove Contacts from List
[**lists_by_listname_delete**](ListsApi.md#lists_by_listname_delete) | **DELETE** /lists/{listName} | Delete List
[**lists_by_listname_get**](ListsApi.md#lists_by_listname_get) | **GET** /lists/{listName} | Get List
[**lists_by_listname_patch**](ListsApi.md#lists_by_listname_patch) | **PATCH** /lists/{listName} | Update List
[**lists_get**](ListsApi.md#lists_get) | **GET** /lists | List Lists
[**lists_post**](ListsApi.md#lists_post) | **POST** /lists | Add List


# **lists_by_listname_contacts_all_post**
> ListDetailsApi5Envelope lists_by_listname_contacts_all_post(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add All Contacts to List

Adds every contact on the account to the list, in the background. Contacts that join start the list's on-add campaigns and automations. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_details_api5_envelope import ListDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add All Contacts to List
        api_response = api_instance.lists_by_listname_contacts_all_post(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_all_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_all_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsApi5Envelope**](ListDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_contacts_by_rule_post**
> ListDetailsApi5Envelope lists_by_listname_contacts_by_rule_post(list_name, list_contact_rule, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Contacts to List by Rule

Adds the contacts that match a rule to the list, in the background. The rule needs at least one complete condition; to add every contact, use the operation for all contacts. Contacts that join start the list's on-add campaigns and automations. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_contact_rule import ListContactRule
from ElasticEmail.models.list_details_api5_envelope import ListDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    list_contact_rule = ElasticEmail.ListContactRule() # ListContactRule | The rule that selects the contacts to add.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Contacts to List by Rule
        api_response = api_instance.lists_by_listname_contacts_by_rule_post(list_name, list_contact_rule, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_by_rule_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_by_rule_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **list_contact_rule** | [**ListContactRule**](ListContactRule.md)| The rule that selects the contacts to add. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsApi5Envelope**](ListDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_contacts_get**
> ContactDetailsListApi5Envelope lists_by_listname_contacts_get(list_name, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Contacts in List

Returns the list's contacts, newest first. Pages reach 100,000 contacts deep (offset + limit); export the contacts to read further. Required Access Level: ViewContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.contact_details_list_api5_envelope import ContactDetailsListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    limit = 50 # int | How many contacts to return. (optional) (default to 50)
    offset = 0 # int | How many contacts to skip. offset + limit can be at most 100,000. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Contacts in List
        api_response = api_instance.lists_by_listname_contacts_get(list_name, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **limit** | **int**| How many contacts to return. | [optional] [default to 50]
 **offset** | **int**| How many contacts to skip. offset + limit can be at most 100,000. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ContactDetailsListApi5Envelope**](ContactDetailsListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_contacts_post**
> ListContactChangesApi5Envelope lists_by_listname_contacts_post(list_name, list_contact_emails, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Contacts to List

Adds existing contacts to the list by address, up to 1,000, and returns once they are on it. The response says, for each address, whether its contact was added, was already on the list, or does not exist. Contacts that join start the list's on-add campaigns and automations, which run in the background. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_contact_changes_api5_envelope import ListContactChangesApi5Envelope
from ElasticEmail.models.list_contact_emails import ListContactEmails
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    list_contact_emails = ElasticEmail.ListContactEmails() # ListContactEmails | Addresses of the contacts to add.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Contacts to List
        api_response = api_instance.lists_by_listname_contacts_post(list_name, list_contact_emails, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **list_contact_emails** | [**ListContactEmails**](ListContactEmails.md)| Addresses of the contacts to add. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListContactChangesApi5Envelope**](ListContactChangesApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_contacts_remove_all_post**
> ListDetailsApi5Envelope lists_by_listname_contacts_remove_all_post(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Remove All Contacts from List

Removes every contact from the list, in the background, and keeps the list. The contacts are not deleted. A removed contact comes back only when it is added again. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_details_api5_envelope import ListDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Remove All Contacts from List
        api_response = api_instance.lists_by_listname_contacts_remove_all_post(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_remove_all_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_remove_all_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsApi5Envelope**](ListDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_contacts_remove_by_rule_post**
> ListDetailsApi5Envelope lists_by_listname_contacts_remove_by_rule_post(list_name, list_contact_rule, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Remove Contacts from List by Rule

Removes the list's contacts that match a rule, in the background. The contacts are not deleted. The rule needs at least one complete condition; to empty the list, use the operation that removes all contacts. A removed contact comes back only when it is added again. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_contact_rule import ListContactRule
from ElasticEmail.models.list_details_api5_envelope import ListDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    list_contact_rule = ElasticEmail.ListContactRule() # ListContactRule | The rule that selects the contacts to remove.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Remove Contacts from List by Rule
        api_response = api_instance.lists_by_listname_contacts_remove_by_rule_post(list_name, list_contact_rule, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_remove_by_rule_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_remove_by_rule_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **list_contact_rule** | [**ListContactRule**](ListContactRule.md)| The rule that selects the contacts to remove. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsApi5Envelope**](ListDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_contacts_remove_post**
> ListContactChangesApi5Envelope lists_by_listname_contacts_remove_post(list_name, list_contact_emails, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Remove Contacts from List

Removes contacts from the list by address, up to 1,000, and returns once they are off it. The contacts are not deleted. The response says, for each address, whether its contact was removed, was not on the list, or does not exist. A removed contact comes back only when it is added again. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_contact_changes_api5_envelope import ListContactChangesApi5Envelope
from ElasticEmail.models.list_contact_emails import ListContactEmails
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    list_contact_emails = ElasticEmail.ListContactEmails() # ListContactEmails | Addresses of the contacts to remove.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Remove Contacts from List
        api_response = api_instance.lists_by_listname_contacts_remove_post(list_name, list_contact_emails, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_contacts_remove_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_contacts_remove_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **list_contact_emails** | [**ListContactEmails**](ListContactEmails.md)| Addresses of the contacts to remove. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListContactChangesApi5Envelope**](ListContactChangesApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_delete**
> Api5Envelope lists_by_listname_delete(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete List

Permanently deletes a list. Its contacts are not deleted. A list that a campaign, segment, sign-up form, landing page or paid product uses is not deleted; the refusal names what uses it. Automations that use the list are marked invalid, so they stop, even when the delete is then refused or fails. An API key without access to automations cannot delete a list that one uses. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api5_envelope import Api5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete List
        api_response = api_instance.lists_by_listname_delete(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**Api5Envelope**](Api5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_get**
> ListDetailsApi5Envelope lists_by_listname_get(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get List

Returns one list. Required Access Level: ViewContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_details_api5_envelope import ListDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact list name.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get List
        api_response = api_instance.lists_by_listname_get(list_name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact list name. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsApi5Envelope**](ListDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_by_listname_patch**
> ListDetailsApi5Envelope lists_by_listname_patch(list_name, list_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Update List

Renames a list or changes whether its recipients can leave only this list. Only the fields in the body change: a field left out, or sent as null, keeps its current value. Campaigns and automations that use the list follow a rename. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_changes import ListChanges
from ElasticEmail.models.list_details_api5_envelope import ListDetailsApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_name = 'list_name_example' # str | Exact current list name.
    list_changes = ElasticEmail.ListChanges() # ListChanges | Values to change.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Update List
        api_response = api_instance.lists_by_listname_patch(list_name, list_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_by_listname_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_by_listname_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_name** | **str**| Exact current list name. | 
 **list_changes** | [**ListChanges**](ListChanges.md)| Values to change. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsApi5Envelope**](ListDetailsApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_get**
> ListDetailsListApi5Envelope lists_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Lists

Returns the account's lists, oldest first. An account without marketing features lists none. Required Access Level: ViewContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_details_list_api5_envelope import ListDetailsListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    limit = 50 # int | How many lists to return. (optional) (default to 50)
    offset = 0 # int | How many lists to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Lists
        api_response = api_instance.lists_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| How many lists to return. | [optional] [default to 50]
 **offset** | **int**| How many lists to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListDetailsListApi5Envelope**](ListDetailsListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **lists_post**
> ListContactChangesApi5Envelope lists_post(list_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add List

Creates a list, empty or with existing contacts given by address. The response says, for each address given, whether its contact was added or the account has no contact with it. Required Access Level: ModifyContacts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.list_contact_changes_api5_envelope import ListContactChangesApi5Envelope
from ElasticEmail.models.list_to_add import ListToAdd
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.ListsApi(api_client)
    list_to_add = ElasticEmail.ListToAdd() # ListToAdd | The list to create.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add List
        api_response = api_instance.lists_post(list_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of ListsApi->lists_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ListsApi->lists_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **list_to_add** | [**ListToAdd**](ListToAdd.md)| The list to create. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ListContactChangesApi5Envelope**](ListContactChangesApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

