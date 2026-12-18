# ElasticEmail.SubAccountsApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**subaccounts_by_email_credits_patch**](SubAccountsApi.md#subaccounts_by_email_credits_patch) | **PATCH** /subaccounts/{email}/credits | Change Subaccount Credits
[**subaccounts_by_email_delete**](SubAccountsApi.md#subaccounts_by_email_delete) | **DELETE** /subaccounts/{email} | Request Subaccount Deletion
[**subaccounts_by_email_get**](SubAccountsApi.md#subaccounts_by_email_get) | **GET** /subaccounts/{email} | Load Subaccount
[**subaccounts_by_email_settings_email_patch**](SubAccountsApi.md#subaccounts_by_email_settings_email_patch) | **PATCH** /subaccounts/{email}/settings/email | Update Subaccount Email Settings
[**subaccounts_get**](SubAccountsApi.md#subaccounts_get) | **GET** /subaccounts | List Subaccounts
[**subaccounts_post**](SubAccountsApi.md#subaccounts_post) | **POST** /subaccounts | Add Subaccount


# **subaccounts_by_email_credits_patch**
> Api5Envelope subaccounts_by_email_credits_patch(email, credit_change, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Change Subaccount Credits

Adds or subtracts email credits. When idempotency is enabled, an Idempotency-Key replays the response to a completed matching request. If the result is not confirmed, check the balance before attempting the change again. Required Access Level: ModifySubAccounts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api5_envelope import Api5Envelope
from ElasticEmail.models.credit_change import CreditChange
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
    api_instance = ElasticEmail.SubAccountsApi(api_client)
    email = 'email_example' # str | The subaccount's email address.
    credit_change = ElasticEmail.CreditChange() # CreditChange | The credit adjustment and optional note.
    idempotency_key = '6f1c2a7e-3b4d-4e8f-9a1b-2c3d4e5f6a7b' # str | Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Change Subaccount Credits
        api_response = api_instance.subaccounts_by_email_credits_patch(email, credit_change, idempotency_key=idempotency_key, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SubAccountsApi->subaccounts_by_email_credits_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SubAccountsApi->subaccounts_by_email_credits_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| The subaccount&#39;s email address. | 
 **credit_change** | [**CreditChange**](CreditChange.md)| The credit adjustment and optional note. | 
 **idempotency_key** | **str**| Makes a retry of this request safe. A repeated request with the same key and the same body gets the stored response of the first one and is not executed again. Generate a new key, e.g. a UUID v4, for each request and reuse it only to retry that request. Keys are scoped to the account and kept for 24 hours after the first request. | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**Api5Envelope**](Api5Envelope.md)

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

# **subaccounts_by_email_delete**
> Api5Envelope subaccounts_by_email_delete(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Request Subaccount Deletion

Sends a deletion confirmation email for a subaccount belonging to the caller. The subaccount is not deleted by this request; deletion requires confirmation through the email. Required Access Level: ModifySubAccounts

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
    api_instance = ElasticEmail.SubAccountsApi(api_client)
    email = 'email_example' # str | The subaccount's email address.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Request Subaccount Deletion
        api_response = api_instance.subaccounts_by_email_delete(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SubAccountsApi->subaccounts_by_email_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SubAccountsApi->subaccounts_by_email_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| The subaccount&#39;s email address. | 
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

# **subaccounts_by_email_get**
> SubaccountDetailsApi5Envelope subaccounts_by_email_get(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Load Subaccount

Returns a subaccount belonging to the caller. API keys are not included. Required Access Level: ViewSubAccounts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.subaccount_details_api5_envelope import SubaccountDetailsApi5Envelope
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
    api_instance = ElasticEmail.SubAccountsApi(api_client)
    email = 'email_example' # str | The subaccount's email address.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Load Subaccount
        api_response = api_instance.subaccounts_by_email_get(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SubAccountsApi->subaccounts_by_email_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SubAccountsApi->subaccounts_by_email_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| The subaccount&#39;s email address. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SubaccountDetailsApi5Envelope**](SubaccountDetailsApi5Envelope.md)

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

# **subaccounts_by_email_settings_email_patch**
> SubaccountDetailsApi5Envelope subaccounts_by_email_settings_email_patch(email, email_settings_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Update Subaccount Email Settings

Changes selected email settings. Omitted or null fields keep their current values. Required Access Level: ModifySubAccounts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_settings_changes import EmailSettingsChanges
from ElasticEmail.models.subaccount_details_api5_envelope import SubaccountDetailsApi5Envelope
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
    api_instance = ElasticEmail.SubAccountsApi(api_client)
    email = 'email_example' # str | The subaccount's email address.
    email_settings_changes = ElasticEmail.EmailSettingsChanges() # EmailSettingsChanges | The settings to change.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Update Subaccount Email Settings
        api_response = api_instance.subaccounts_by_email_settings_email_patch(email, email_settings_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SubAccountsApi->subaccounts_by_email_settings_email_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SubAccountsApi->subaccounts_by_email_settings_email_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| The subaccount&#39;s email address. | 
 **email_settings_changes** | [**EmailSettingsChanges**](EmailSettingsChanges.md)| The settings to change. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SubaccountDetailsApi5Envelope**](SubaccountDetailsApi5Envelope.md)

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

# **subaccounts_get**
> SubaccountDetailsListApi5Envelope subaccounts_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Subaccounts

Returns a page of the caller's subaccounts without API keys. Required Access Level: ViewSubAccounts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.subaccount_details_list_api5_envelope import SubaccountDetailsListApi5Envelope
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
    api_instance = ElasticEmail.SubAccountsApi(api_client)
    limit = 50 # int | The maximum number of subaccounts to return. (optional) (default to 50)
    offset = 0 # int | The number of subaccounts to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Subaccounts
        api_response = api_instance.subaccounts_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SubAccountsApi->subaccounts_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SubAccountsApi->subaccounts_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| The maximum number of subaccounts to return. | [optional] [default to 50]
 **offset** | **int**| The number of subaccounts to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SubaccountDetailsListApi5Envelope**](SubaccountDetailsListApi5Envelope.md)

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

# **subaccounts_post**
> SubaccountCreatedApi5Envelope subaccounts_post(subaccount_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Subaccount

Creates a subaccount and returns its newly created default API key. The key normally expires after 48 hours; the parent account's settings can change that expiry. API v5 does not provide a later key retrieval operation, but legacy API operations may still return the same key. The new API key is limited to access levels held by the calling key. Creation also creates SMTP credentials and requires the caller to hold SendHttp. Required Access Level: ModifySubAccounts

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.subaccount_created_api5_envelope import SubaccountCreatedApi5Envelope
from ElasticEmail.models.subaccount_to_add import SubaccountToAdd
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
    api_instance = ElasticEmail.SubAccountsApi(api_client)
    subaccount_to_add = ElasticEmail.SubaccountToAdd() # SubaccountToAdd | The subaccount to create.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Subaccount
        api_response = api_instance.subaccounts_post(subaccount_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SubAccountsApi->subaccounts_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SubAccountsApi->subaccounts_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **subaccount_to_add** | [**SubaccountToAdd**](SubaccountToAdd.md)| The subaccount to create. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SubaccountCreatedApi5Envelope**](SubaccountCreatedApi5Envelope.md)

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

