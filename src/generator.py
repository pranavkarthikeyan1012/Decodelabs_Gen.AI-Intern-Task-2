import asyncio
from google.genai import types
from config import client, MODEL_NAME

semaphore = asyncio.Semaphore(3)


async def generate_content(prompt, temperature=0.7, top_p=0.9):

	async with semaphore:

		for attempt in range(4):

			try:

				response = await client.aio.models.generate_content(
					model=MODEL_NAME,
					contents=prompt,
					config=types.GenerateContentConfig(
						temperature=temperature,
						top_p=top_p,
						max_output_tokens=500
					)
				)

				if not response.text:
					raise ValueError("The API returned an empty response.")

				return response.text

			except Exception as error:

				if attempt == 3:
					raise RuntimeError(
						f"Content generation failed: {error}"
					) from error

				wait_time = 2 ** attempt

				print(f"Request failed: {error}")
				print(f"Retrying in {wait_time} seconds...")

				await asyncio.sleep(wait_time)


async def generate_platform_content(
	platform,
	prompt,
	temperature,
	top_p
):

	try:

		result = await generate_content(
			prompt,
			temperature,
			top_p
		)

		return platform, result

	except Exception as error:

		return platform, f"Generation failed: {error}"


async def generate_multiple(
	prompts,
	temperature=0.7,
	top_p=0.9
):

	tasks = [
		asyncio.create_task(
			generate_platform_content(
				platform,
				prompt,
				temperature,
				top_p
			)
		)
		for platform, prompt in prompts
	]

	results = []

	for task in asyncio.as_completed(tasks):

		result = await task
		results.append(result)

	return results