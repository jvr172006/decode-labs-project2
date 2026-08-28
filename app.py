from src.copywriter import generate_copy


def main():
    print("=" * 60)
    print("   AUTOMATED COPYWRITING & TONE TRANSFORMER")
    print("=" * 60)

    product_name = input("\nEnter Product Name: ")
    platform = input("Enter Platform (LinkedIn/Instagram/Email): ")
    tone = input("Enter Tone (Professional/Friendly/Luxury/Exciting): ")
    description = input("Enter Product Description: ")

    try:
        temperature = float(input("Enter Temperature (0.0 - 1.0): "))
        top_p = float(input("Enter Top_P (0.0 - 1.0): "))

        if not 0 <= temperature <= 1:
            raise ValueError("Temperature must be between 0 and 1.")

        if not 0 <= top_p <= 1:
            raise ValueError("Top_P must be between 0 and 1.")

    except ValueError as e:
        print(f"\nInvalid input: {e}")
        return

    print("\nGenerating marketing copy...\n")

    result = generate_copy(
        product_name=product_name,
        platform=platform,
        tone=tone,
        description=description,
        temperature=temperature,
        top_p=top_p
    )

    print("-" * 60)
    print(result)
    print("-" * 60)


if __name__ == "__main__":
    main()