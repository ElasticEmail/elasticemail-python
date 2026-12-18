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
