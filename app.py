from medicine_engine import MedicineEngine

engine = MedicineEngine("medicine_database.json")

print("=" * 60)
print("💊 MEDIDECODE AI")
print("Understand Your Medicines Better")
print("=" * 60)

medicine_name = input("\nEnter medicine name: ")

result = engine.search_medicine(medicine_name)

if result is None:

    print("\n❌ Medicine not found in database.")

else:

    print("\n💊 MEDICINE INFORMATION")
    print("-" * 50)

    print("\n✅ Uses:")
    for item in result["uses"]:
        print(f"• {item}")

    print("\n🧠 How It Works:")
    print(result["how_it_works"])

    print("\n⚠️ Side Effects:")
    for item in result["side_effects"]:
        print(f"• {item}")

    print("\n🚫 Warnings:")
    for item in result["warnings"]:
        print(f"• {item}")

    print("\n👶 Child Guidance:")
    print(result["age_guidance"]["child"])

    print("\n🧑 Adult Guidance:")
    print(result["age_guidance"]["adult"])

    print("\n👴 Senior Guidance:")
    print(result["age_guidance"]["senior"])

    print(
        f"\n🛡 Safety Score: {engine.calculate_safety_score(result)}/10"
    )

print("\n" + "=" * 60)
print("DISCLAIMER:")
print("This tool is for educational purposes only.")
print("Always consult a licensed healthcare professional.")
print("=" * 60)
