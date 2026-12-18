import asyncio
from cli import get_arguments
from models import CopywritingRequest, ContentLengthValidator
from prompt_template import build_prompt
from generator import generate_multiple


async def main():

	args = get_arguments()

	try:

		request = CopywritingRequest(
			product_name=args.product,
			description=args.description,
			platform=args.platform,
			tone=args.tone,
			temperature=args.temperature,
			top_p=args.top_p
		)

	except Exception as error:

		print(f"\nInvalid Input: {error}")
		return

	if args.all_platforms:
		platforms = ["Instagram", "LinkedIn", "Email"]
	else:
		platforms = [request.platform]

	prompts = [
		(
			platform,
			build_prompt(
				request.product_name,
				request.description,
				platform,
				request.tone
			)
		)
		for platform in platforms
	]

	print("\nGENERATING CONTENT...\n")

	results = await generate_multiple(
		prompts,
		request.temperature,
		request.top_p
	)

	for platform, result in results:

		print(f"\n{'=' * 60}")
		print(f"{platform.upper()} MARKETING CONTENT")
		print(f"{'=' * 60}\n")

		if result.startswith("Generation failed:"):
			print(result)
			continue

		try:

			validator = ContentLengthValidator(
				content=result
			)

			word_count = validator.validate_word_count()

			print(result)
			print(f"\nWord Count: {word_count}")
			print("Length Validation: Passed")

		except Exception as error:

			print(result)
			print(f"\nLength Validation Failed: {error}")


if __name__ == "__main__":

	asyncio.run(main())