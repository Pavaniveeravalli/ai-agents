def generate_outreach(data):

    subject = f"🚀 Transforming {data.target_industry} with {data.product}"

    email = f"""
Subject: {subject}

Hi {data.target_role},

I hope you're doing well.

I’m reaching out from {data.startup_name}, where we help organizations
in the {data.target_industry} sector improve their operations using
{data.product}.

Many companies are adopting modern solutions to improve efficiency
and decision making. Our platform helps teams streamline workflows
and achieve better results.

Would you be open to a quick 10-minute conversation to explore
whether this could benefit your organization?

Best regards
Sales Team
{data.startup_name}
"""

    linkedin = f"""
Hi {data.target_role},

I came across your profile while researching leaders in the
{data.target_industry} space.

I work with {data.startup_name}, where we help companies improve
their operations using {data.product}.

I'd love to connect and share how teams are using this solution.

Looking forward to connecting!
"""

    return {
        "subject": subject,
        "email": email,
        "linkedin_message": linkedin
    }