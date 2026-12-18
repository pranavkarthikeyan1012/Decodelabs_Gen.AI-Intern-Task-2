import asyncio
import json
from pathlib import Path
from models import (
	CopywritingRequest,
	GeneratedContent,
	BatchOutput,
	ContentLengthValidator
)
from prompt_template import build_prompt
from generator import generate_multiple


async def process_batch(input_file):

	input_path = Path(input_file)

	if not input_path.exists():
		print("Input file not found.")
		return

	try:

		with open(input_path, "r", encoding="utf-8") as file:
			products = json.load(file)

	except json.JSONDecodeError:
		print("Invalid JSON format in input file.")
		return

	if not isinstance(products, list):
		print("Input JSON must contain a list of products.")
		return

	platforms = ["Instagram", "LinkedIn", "Email"]

	prompts = []

	for product in products:

		for platform in platforms:

			try:

				request = CopywritingRequest(
					product_name=product["product_name"],
					description=product["description"],
					platform=platform,
					tone=product["tone"],
					temperature=0.7,
					top_p=0.9
				)

				prompt = build_prompt(
					request.product_name,
					request.description,
					request.platform,
					request.tone
				)

				label = f"{request.product_name} - {request.platform}"

				prompts.append((label, prompt))

			except Exception as error:

				print(f"Invalid product data: {error}")

	if not prompts:
		print("No valid generation requests found.")
		return

	print(f"\nTotal generation requests: {len(prompts)}")
	print("\nStarting bulk content generation...\n")

	results = await generate_multiple(
		prompts,
		temperature=0.7,
		top_p=0.9
	)

	output = []
	success_count = 0
	failure_count = 0

	for label, content in results:

		if content.startswith("Generation failed:"):

			print(f"Generation failed: {label}")
			failure_count += 1
			continue

		try:

			validator = ContentLengthValidator(
				content=content
			)

			word_count = validator.validate_word_count()

			product_name, platform = label.rsplit(" - ", 1)

			result = GeneratedContent(
				product_name=product_name,
				platform=platform,
				content=content
			)

			output.append(result)
			success_count += 1

			print(f"Completed: {label} ({word_count} words)")

		except Exception as error:

			print(f"Validation failed for {label}: {error}")
			failure_count += 1

	validated_output = BatchOutput(results=output)

	output_path = Path("data/generated_content.json")
	output_path.parent.mkdir(parents=True, exist_ok=True)

	with open(output_path, "w", encoding="utf-8") as file:

		json.dump(
			validated_output.model_dump(),
			file,
			indent=4,
			ensure_ascii=False
		)

	print("\nBULK GENERATION COMPLETED")
	print(f"Successful outputs: {success_count}")
	print(f"Failed or rejected outputs: {failure_count}")
	print(f"Saved to: {output_path}")


if __name__ == "__main__":

	asyncio.run(
		process_batch("data/products.json")
	)