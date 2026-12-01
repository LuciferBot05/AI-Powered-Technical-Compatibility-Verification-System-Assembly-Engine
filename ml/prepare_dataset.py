
import json
import csv
import random
from pathlib import Path

BASE_DIR = Path(__file__).parent

# Load original component dataset
with open(BASE_DIR / "pc-builder-parts.json", "r", encoding="utf-8") as f:
    data = json.load(f)

cpus = data.get("cpu", [])
motherboards = data.get("motherboard", [])
rams = data.get("ram", [])
gpus = data.get("gpu", [])
psus = data.get("psu", [])
cases = data.get("case", [])

random.seed(42)
rows = []
TARGET_ROWS = 12000


def normalize(value):
    return str(value).upper().replace("AMD ", "").strip()


def normalize_form(value):
    aliases = {
        "MICRO-ATX": "MATX",
        "M-ATX": "MATX",
        "MINI-ITX": "ITX",
        "E-ATX": "E-ATX",
    }
    value = normalize(value)
    return aliases.get(value, value)


# Generate random PC component combinations
attempts = 0
max_attempts = TARGET_ROWS * 3

while len(rows) < TARGET_ROWS and attempts < max_attempts:
    attempts += 1

    cpu = random.choice(cpus)
    mb = random.choice(motherboards)
    ram = random.choice(rams)
    gpu = random.choice(gpus)
    psu = random.choice(psus)
    case = random.choice(cases)

    # Read specifications
    cpu_socket = cpu.get("socket")
    mb_socket = mb.get("socket")
    ram_type = ram.get("ram_type")
    mb_ram_type = mb.get("ram_type")

    chipset = mb.get("chipset")
    supported_chipsets = cpu.get("supported_chipsets", [])

    cpu_power = cpu.get("tdp_w")
    gpu_power = gpu.get("tgp_w")
    psu_power = psu.get("wattage_w")

    gpu_length = gpu.get("length_mm")
    max_gpu_length = case.get("max_gpu_length_mm")

    mb_form = mb.get("form_factor")
    supported_forms = case.get("supports_form_factors", [])

    # Skip incomplete specifications
    required = [
        cpu_socket, mb_socket, ram_type, mb_ram_type,
        chipset, cpu_power, gpu_power, psu_power,
        gpu_length, max_gpu_length, mb_form
    ]

    if any(value is None for value in required):
        continue

    if not supported_chipsets or not supported_forms:
        continue

    # Compatibility checks
    socket_match = normalize(cpu_socket) == normalize(mb_socket)

    chipset_match = normalize(chipset) in [
        normalize(item) for item in supported_chipsets
    ]

    ram_match = normalize(ram_type) == normalize(mb_ram_type)

    # Dataset rule: CPU + GPU + 150W overhead, with 20% margin
    required_power = (cpu_power + gpu_power + 150) * 1.20
    power_deficit = int(psu_power <= required_power)

    gpu_fits = int(gpu_length <= max_gpu_length)

    normalized_forms = [
        normalize_form(item) for item in supported_forms
    ]

    form_factor_fits = int(
        normalize_form(mb_form) in normalized_forms
    )

    # Final label: 1 = compatible, 0 = incompatible
    label = int(
        socket_match
        and chipset_match
        and ram_match
        and power_deficit == 0
        and gpu_fits == 1
        and form_factor_fits == 1
    )

    rows.append({
        "cpu_id": cpu.get("id", ""),
        "mb_id": mb.get("id", ""),
        "ram_id": ram.get("id", ""),
        "gpu_id": gpu.get("id", ""),
        "psu_id": psu.get("id", ""),
        "case_id": case.get("id", ""),
        "cpu_socket": cpu_socket,
        "mb_socket": mb_socket,
        "chipset_match": int(chipset_match),
        "ram_type": ram_type,
        "mb_ram_type": mb_ram_type,
        "power_deficit": power_deficit,
        "gpu_fits": gpu_fits,
        "form_factor_fits": form_factor_fits,
        "label": label
    })


if not rows:
    raise ValueError(
        "No rows generated. Check the JSON specification fields."
    )

# Save improved dataset
output_path = BASE_DIR / "compatibility_dataset_improved.csv"

with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

compatible = sum(row["label"] == 1 for row in rows)
incompatible = sum(row["label"] == 0 for row in rows)

print("\nIMPROVED DATASET GENERATED")
print("-------------------------")
print("Total rows:", len(rows))
print("Compatible:", compatible)
print("Incompatible:", incompatible)
print("Attempts:", attempts)
print("Saved at:", output_path)

