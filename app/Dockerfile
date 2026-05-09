# Step 1: Base image ని తీసుకోవడం
FROM python:3.9-slim

# Step 2: కంటైనర్ లోపల ఒక ఫోల్డర్ క్రియేట్ చేయడం
WORKDIR /app

# Step 3: Requirements ఫైల్‌ని కంటైనర్ లోకి కాపీ చేయడం
COPY requirements.txt .

# Step 4: అవసరమైన లైబ్రరీస్ ని ఇన్‌స్టాల్ చేయడం
RUN pip install -r requirements.txt

# Step 5: మన కోడ్ మొత్తాన్ని కంటైనర్ లోకి కాపీ చేయడం
COPY . .

# Step 6: అప్లికేషన్ రన్ అయ్యే పోర్ట్ ని చెప్పడం
EXPOSE 5000

# Step 7: అప్లికేషన్‌ను స్టార్ట్ చేసే కమాండ్
CMD ["python", "app.py"]
