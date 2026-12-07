def analyze_dockerfile(path):
    with open(path, "r") as file:
        content = file.read()
        score = 100
        findings = []

        if "ENV" in content:
            score -= 20
            findings.append("Hardcoded secrets (ENV)")

        if "USER root" in content:
            score -= 30
            findings.append("Container runs as root")

        if "apt-get install" in content:
            score -= 10
            findings.append("Extra packages increase attack surface")

        if "COPY ." in content:
            score -= 15
            findings.append("May copy sensitive local files")

        if "python:3.12-slim" in content:
            findings.append("✓ Uses minimal base image")

        if ("USER 1000" or "USER app") in content:
            findings.append("✓ Non-root user configured")

        if "--no-cache-dir" in content:
            findings.append("✓ Reduces image size and cache risks")

        return (f"{score}/100", findings)


files = ["Dockerfile_low", "Dockerfile_medium", "Dockerfile_high"]

for file in files:
    score, findings = analyze_dockerfile(file)
    print(f"\nfile: {file}")
    print(f"\nscore: {score}")
    print("\nfindings:")
    for finding in findings:
        print(f"• {finding}")

    if score >= 90:
        print("\nDEPLOY")
    elif score >= 70:
        print("\nDEPLOY WITH CAUTION")
    else:
        print("\nDO NOT DEPLOY")
