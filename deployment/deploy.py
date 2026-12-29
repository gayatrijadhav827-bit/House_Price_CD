import os
import shutil


def deploy_model():
    source = "models/house_price_model.pkl"
    destination = "deployment/house_price_model.pkl"

    if not os.path.exists(source):
        raise FileNotFoundError("Trained model not found. Run training first.")

    os.makedirs("deployment", exist_ok=True)
    shutil.copy2(source, destination)

    with open("deployment/deployment_status.txt", "w", encoding="utf-8") as file:
        file.write("Model deployment simulation completed successfully.\n")

    print("Deployment simulation completed successfully!")


if __name__ == "__main__":
    deploy_model()
