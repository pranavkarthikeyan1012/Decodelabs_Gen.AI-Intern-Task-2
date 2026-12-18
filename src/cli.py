import argparse


def get_arguments():

	parser = argparse.ArgumentParser(
		description="Automated Copywriting and Tone Transformer"
	)

	parser.add_argument(
		"--product",
		required=True,
		help="Name of the product"
	)

	parser.add_argument(
		"--description",
		required=True,
		help="Description of the product"
	)

	parser.add_argument(
		"--platform",
		required=True,
		choices=["Instagram", "LinkedIn", "Email"],
		help="Target marketing platform"
	)

	parser.add_argument(
		"--tone",
		required=True,
		choices=["Professional", "Witty", "Casual", "Persuasive", "Friendly"],
		help="Writing tone"
	)

	parser.add_argument(
		"--temperature",
		type=float,
		default=0.7,
		help="Controls creativity (0.0 to 2.0)"
	)

	parser.add_argument(
		"--top-p",
		type=float,
		default=0.9,
		help="Controls sampling diversity (0.0 to 1.0)"
	)

	parser.add_argument(
		"--all-platforms",
		action="store_true",
		help="Generate content for all supported platforms"
	)

	return parser.parse_args()