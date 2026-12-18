PLATFORM_INSTRUCTIONS = {
	"instagram": """
Create an engaging Instagram caption.
Use an attention-grabbing opening line.
Use relevant emojis and hashtags.
Keep the content concise and engaging.
Include a suitable call to action.
""",

	"linkedin": """
Create professional LinkedIn marketing content.
Focus on the product's value and benefits.
Use a professional and informative writing style.
Encourage audience engagement.
Include a suitable call to action.
""",

	"email": """
Create a marketing email.
Include a suitable subject line.
Write a persuasive and engaging email body.
Maintain a clear structure.
End with a suitable call to action.
"""
}


TONE_INSTRUCTIONS = {
	"professional": "Use clear, polished and business-appropriate language.",
	"witty": "Use clever humor, wordplay and an engaging personality.",
	"casual": "Use relaxed, conversational and natural language.",
	"persuasive": "Emphasize the product's value and encourage the audience to take action.",
	"friendly": "Use warm, approachable and welcoming language."
}


def build_prompt(product_name, description, platform, tone):

	platform_instruction = PLATFORM_INSTRUCTIONS.get(
		platform.lower(),
		"Create engaging marketing content."
	)

	tone_instruction = TONE_INSTRUCTIONS.get(
		tone.lower(),
		"Use an appropriate writing style."
	)

	template = """
You are an expert marketing copywriter.

Your task is to generate high-quality marketing content
for the following product.

PRODUCT DETAILS

Product Name: {product_name}

Product Description: {description}

TARGET PLATFORM: {platform}

WRITING TONE: {tone}

PLATFORM INSTRUCTIONS:
{platform_instruction}

TONE INSTRUCTIONS:
{tone_instruction}

CONTENT REQUIREMENTS:

1. Create original, engaging and readable content.
2. Match the requested writing tone.
3. Follow the conventions of the target platform.
4. Highlight relevant product features and benefits.
5. Avoid unnecessary repetition.
6. Do not invent product specifications, statistics,
   certifications, customer reviews or guarantees.
7. Use only information supported by the product description.
8. Include a suitable call to action.
9. Keep the content relevant to the target audience.

Generate only the final marketing content.
"""

	return template.format(
		product_name=product_name,
		description=description,
		platform=platform,
		tone=tone,
		platform_instruction=platform_instruction,
		tone_instruction=tone_instruction
	)