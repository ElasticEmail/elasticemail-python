# ElasticEmail.SecurityApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**security_apikeys_by_name_delete**](SecurityApi.md#security_apikeys_by_name_delete) | **DELETE** /security/apikeys/{name} | Delete API Key
[**security_apikeys_by_name_get**](SecurityApi.md#security_apikeys_by_name_get) | **GET** /security/apikeys/{name} | Load API Key
[**security_apikeys_by_name_patch**](SecurityApi.md#security_apikeys_by_name_patch) | **PATCH** /security/apikeys/{name} | Update API Key
[**security_apikeys_get**](SecurityApi.md#security_apikeys_get) | **GET** /security/apikeys | List API Keys
[**security_apikeys_post**](SecurityApi.md#security_apikeys_post) | **POST** /security/apikeys | Add API Key
[**security_smtp_by_name_delete**](SecurityApi.md#security_smtp_by_name_delete) | **DELETE** /security/smtp/{name} | Delete SMTP Credential
[**security_smtp_by_name_get**](SecurityApi.md#security_smtp_by_name_get) | **GET** /security/smtp/{name} | Load SMTP Credential
[**security_smtp_by_name_patch**](SecurityApi.md#security_smtp_by_name_patch) | **PATCH** /security/smtp/{name} | Update SMTP Credential
[**security_smtp_get**](SecurityApi.md#security_smtp_get) | **GET** /security/smtp | List SMTP Credentials
[**security_smtp_post**](SecurityApi.md#security_smtp_post) | **POST** /security/smtp | Add SMTP Credential


# **security_apikeys_by_name_delete**
> Api5Envelope security_apikeys_by_name_delete(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete API Key

Deletes an API key. Calls made with it are refused from then on, including calls already on their way. A key can only delete a key whose access levels it holds itself; it can delete itself. Required Access Level: ModifyAccessTokens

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
    api_instance = ElasticEmail.SecurityApi(api_client)
    name = 'name_example' # str | Name of the API key.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete API Key
        api_response = api_instance.security_apikeys_by_name_delete(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_apikeys_by_name_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_apikeys_by_name_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the API key. | 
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

# **security_apikeys_by_name_get**
> ApiKeyDetailsApi5Envelope security_apikeys_by_name_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Load API Key

Returns an API key, including whether it has expired. Its token is never included. Required Access Level: ViewAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api_key_details_api5_envelope import ApiKeyDetailsApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    name = 'name_example' # str | Name of the API key.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Load API Key
        api_response = api_instance.security_apikeys_by_name_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_apikeys_by_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_apikeys_by_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the API key. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ApiKeyDetailsApi5Envelope**](ApiKeyDetailsApi5Envelope.md)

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

# **security_apikeys_by_name_patch**
> ApiKeyDetailsApi5Envelope security_apikeys_by_name_patch(name, api_key_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Update API Key

Changes an API key. Only the fields in the body change: a field left out, or sent as null, keeps its current value. AccessLevels (or Preset) and AllowedIpRanges replace the current values as a whole. The token stays the same and is not returned. A key can only change a key whose access levels it holds itself, and only grant levels it holds and that are on the account's plan. Required Access Level: ModifyAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api_key_changes import ApiKeyChanges
from ElasticEmail.models.api_key_details_api5_envelope import ApiKeyDetailsApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    name = 'name_example' # str | Name of the API key.
    api_key_changes = ElasticEmail.ApiKeyChanges() # ApiKeyChanges | Values to change
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Update API Key
        api_response = api_instance.security_apikeys_by_name_patch(name, api_key_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_apikeys_by_name_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_apikeys_by_name_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| Name of the API key. | 
 **api_key_changes** | [**ApiKeyChanges**](ApiKeyChanges.md)| Values to change | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ApiKeyDetailsApi5Envelope**](ApiKeyDetailsApi5Envelope.md)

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

# **security_apikeys_get**
> ApiKeyDetailsListApi5Envelope security_apikeys_get(x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List API Keys

Returns every API key of the account. Tokens are never included. Required Access Level: ViewAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api_key_details_list_api5_envelope import ApiKeyDetailsListApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List API Keys
        api_response = api_instance.security_apikeys_get(x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_apikeys_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_apikeys_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**ApiKeyDetailsListApi5Envelope**](ApiKeyDetailsListApi5Envelope.md)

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

# **security_apikeys_post**
> NewApiKeyApi5Envelope security_apikeys_post(api_key_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add API Key

Creates an API key and returns its token. The token is returned in this response only and can never be read again, by any operation: store it before doing anything else. If it is lost, delete the key and create a new one. Grant either a list of AccessLevels or a Preset. A key can only grant access levels it holds itself, and only those on the account's plan. To create a key for a sub-account, send the sub-account's email in the X-ElasticEmail-ImpersonateAs header. Required Access Level: ModifyAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.api_key_to_add import ApiKeyToAdd
from ElasticEmail.models.new_api_key_api5_envelope import NewApiKeyApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    api_key_to_add = ElasticEmail.ApiKeyToAdd() # ApiKeyToAdd | API key to create
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add API Key
        api_response = api_instance.security_apikeys_post(api_key_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_apikeys_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_apikeys_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **api_key_to_add** | [**ApiKeyToAdd**](ApiKeyToAdd.md)| API key to create | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**NewApiKeyApi5Envelope**](NewApiKeyApi5Envelope.md)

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

# **security_smtp_by_name_delete**
> Api5Envelope security_smtp_by_name_delete(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete SMTP Credential

Deletes an SMTP credential. SMTP logins with it are refused from then on. The key making this call must itself be able to send (SendHttp). Required Access Level: ModifyAccessTokens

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
    api_instance = ElasticEmail.SecurityApi(api_client)
    name = 'name_example' # str | The SMTP username of the credential.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete SMTP Credential
        api_response = api_instance.security_smtp_by_name_delete(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_smtp_by_name_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_smtp_by_name_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| The SMTP username of the credential. | 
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

# **security_smtp_by_name_get**
> SmtpCredentialDetailsApi5Envelope security_smtp_by_name_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Load SMTP Credential

Returns an SMTP credential, including whether it has expired. Its password is never included. Required Access Level: ViewAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.smtp_credential_details_api5_envelope import SmtpCredentialDetailsApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    name = 'name_example' # str | The SMTP username of the credential.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Load SMTP Credential
        api_response = api_instance.security_smtp_by_name_get(name, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_smtp_by_name_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_smtp_by_name_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| The SMTP username of the credential. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SmtpCredentialDetailsApi5Envelope**](SmtpCredentialDetailsApi5Envelope.md)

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

# **security_smtp_by_name_patch**
> SmtpCredentialDetailsApi5Envelope security_smtp_by_name_patch(name, smtp_credential_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Update SMTP Credential

Changes an SMTP credential. Only the fields in the body change: a field left out, or sent as null, keeps its current value. AllowedIpRanges replaces the current ranges as a whole. The password stays the same and is not returned. The key making this call must itself be able to send (SendHttp). Required Access Level: ModifyAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.smtp_credential_changes import SmtpCredentialChanges
from ElasticEmail.models.smtp_credential_details_api5_envelope import SmtpCredentialDetailsApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    name = 'name_example' # str | The SMTP username of the credential.
    smtp_credential_changes = ElasticEmail.SmtpCredentialChanges() # SmtpCredentialChanges | Values to change
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Update SMTP Credential
        api_response = api_instance.security_smtp_by_name_patch(name, smtp_credential_changes, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_smtp_by_name_patch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_smtp_by_name_patch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **name** | **str**| The SMTP username of the credential. | 
 **smtp_credential_changes** | [**SmtpCredentialChanges**](SmtpCredentialChanges.md)| Values to change | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SmtpCredentialDetailsApi5Envelope**](SmtpCredentialDetailsApi5Envelope.md)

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

# **security_smtp_get**
> SmtpCredentialDetailsListApi5Envelope security_smtp_get(x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List SMTP Credentials

Returns every SMTP credential of the account. Passwords are never included. Required Access Level: ViewAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.smtp_credential_details_list_api5_envelope import SmtpCredentialDetailsListApi5Envelope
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List SMTP Credentials
        api_response = api_instance.security_smtp_get(x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_smtp_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_smtp_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SmtpCredentialDetailsListApi5Envelope**](SmtpCredentialDetailsListApi5Envelope.md)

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

# **security_smtp_post**
> NewSmtpCredentialApi5Envelope security_smtp_post(smtp_credential_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add SMTP Credential

Creates an SMTP credential and returns its password. The password is returned in this response only and can never be read again, by any operation: store it before doing anything else. If it is lost, delete the credential and create a new one. The credential can only send email over SMTP, using Name as the username; the key making this call must itself be able to send (SendHttp). To create a credential for a sub-account, send the sub-account's email in the X-ElasticEmail-ImpersonateAs header. Required Access Level: ModifyAccessTokens

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.new_smtp_credential_api5_envelope import NewSmtpCredentialApi5Envelope
from ElasticEmail.models.smtp_credential_to_add import SmtpCredentialToAdd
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
    api_instance = ElasticEmail.SecurityApi(api_client)
    smtp_credential_to_add = ElasticEmail.SmtpCredentialToAdd() # SmtpCredentialToAdd | SMTP credential to create
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add SMTP Credential
        api_response = api_instance.security_smtp_post(smtp_credential_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SecurityApi->security_smtp_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SecurityApi->security_smtp_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **smtp_credential_to_add** | [**SmtpCredentialToAdd**](SmtpCredentialToAdd.md)| SMTP credential to create | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**NewSmtpCredentialApi5Envelope**](NewSmtpCredentialApi5Envelope.md)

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

