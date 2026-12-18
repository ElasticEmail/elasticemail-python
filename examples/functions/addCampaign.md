# Add Campaign

This guide will walk you through the process of creating your first campaign using the Python library. 

*Required Access Level: ModifyCampaigns*

## What's a campaign?
When using Elastic Email, when you send an email to any group of contacts we call that a "campaign".

To send a campaign you need a template (which becomes the email body itself) and you need contacts (the recipients who receive the email).

## Preparation
Install Python 3.

Install ElasticEmail library.

Eg. run in terminal `pip install ElasticEmail` to install from PyPi repository.

Create a new Python file `snippet.py` and open it in editor of your preference eg. PyCharm (https://www.jetbrains.com/pycharm/download/)

## Let's dig into the code

Put the below code to your file.

Load libraries using below code:

```python
import os
import sys
import ElasticEmail
from ElasticEmail.models.campaign_to_save import CampaignToSave
from ElasticEmail.models.campaign_recipients import CampaignRecipients
from ElasticEmail.models.campaign_status import CampaignStatus
from ElasticEmail.models.campaign_content import CampaignContent
from pprint import pprint
```

Read your API key from the `ELASTICEMAIL_API_KEY` environment variable and stop with a clear message if it isn't set (remember to check a required access level).

Defining the host is optional and defaults to https://api.elasticemail.com/v5

```python
configuration = ElasticEmail.Configuration()
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key
```

Pass configuration to an api client and make it instance available under `api_client` name:
```
with ElasticEmail.ApiClient(configuration) as api_client:
```

Create an instance of CampaignsApi that will be used to create a campaign.

```python
    api_instance = ElasticEmail.CampaignsApi(api_client)
```

Create an example campaign object:
- Name: defines campaign name by which you can identify it later
- Recipients: define your audience
- Conent: define your message details
- Status: define status in which campaign should be created

> Find out more by checking our API's documentation: https://elasticemail.com/developers/api-documentation/rest-api#operation/campaignsPost

Send will be triggered immediately or postponed, depending on given options. 
Because we define `Status` as `Draft`, so in this case it will be postponed and campaign will be added to drafts.


```python
    campaign = CampaignToSave(
        Content=[
            CampaignContent(
                From="example@email.test",
                ReplyTo="example@email.test",
                Subject="Hello",
                TemplateName="hello_template",
            ),
        ],
        Name="hello campaign",
        Status=CampaignStatus("Draft"),
        Recipients=CampaignRecipients(
            ListNames=[
                "my list name",
            ],
        ),
    )
```

Use try & except block to call `campaigns_post` method from the API to create a campaign: 

```python
    try:
        # Add Campaign
        api_response = api_instance.campaigns_post(campaign_to_save=campaign)
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling CampaignsApi->campaigns_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```


## The whole code to copy and paste:

```python
import os
import sys
import ElasticEmail
from ElasticEmail.models.campaign_to_save import CampaignToSave
from ElasticEmail.models.campaign_recipients import CampaignRecipients
from ElasticEmail.models.campaign_status import CampaignStatus
from ElasticEmail.models.campaign_content import CampaignContent
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Add Campaign
Example api call that creates a new campaign.
Send will be triggered immediately or postponed, depending on given options.
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.CampaignsApi(api_client)

    campaign = CampaignToSave(
        Content=[
            CampaignContent(
                From="example@email.test",
                ReplyTo="example@email.test",
                Subject="Hello",
                TemplateName="hello_template",
            ),
        ],
        Name="hello campaign",
        Status=CampaignStatus("Draft"),
        Recipients=CampaignRecipients(
            ListNames=[
                "my list name",
            ],
        ),
    ) # CampaignToSave | JSON representation of a campaign

    # example passing only required values which don't have defaults set
    try:
        # Add Campaign
        api_response = api_instance.campaigns_post(campaign_to_save=campaign)
        pprint(api_response.data)
    except ElasticEmail.ApiException as e:
        print("Exception when calling CampaignsApi->campaigns_post: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))
```

## Run the code
Set your API key in the environment, then run the file:
```
export ELASTICEMAIL_API_KEY=...
python3 snippet.py
```
