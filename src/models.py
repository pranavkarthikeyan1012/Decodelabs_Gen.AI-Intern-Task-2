from pydantic import BaseModel, Field
from typing import Literal


class CopywritingRequest(BaseModel):

	product_name: str = Field(
		min_length=2,
		max_length=100
	)

	description: str = Field(
		min_length=10,
		max_length=1000
	)

	platform: Literal[
		"Instagram",
		"LinkedIn",
		"Email"
	]

	tone: Literal[
		"Professional",
		"Witty",
		"Casual",
		"Persuasive",
		"Friendly"
	]

	temperature: float = Field(
		default=0.7,
		ge=0.0,
		le=2.0
	)

	top_p: float = Field(
		default=0.9,
		gt=0.0,
		le=1.0
	)


class GeneratedContent(BaseModel):

	product_name: str

	platform: Literal[
		"Instagram",
		"LinkedIn",
		"Email"
	]

	content: str = Field(
		min_length=1
	)


class BatchOutput(BaseModel):

	results: list[GeneratedContent]

class ContentLengthValidator(BaseModel):

	content: str = Field(
		min_length=20,
		max_length=3000
	)

	def validate_word_count(self):

		word_count = len(self.content.split())

		if word_count < 30:
			raise ValueError("Generated content is too short.")

		if word_count > 300:
			raise ValueError("Generated content is too long.")

		return word_count