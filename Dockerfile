# Use a base Triton image with Python support
# Use a tag that includes 'py3' and is relatively recent (e.g., 23.09-py3)
FROM nvcr.io/nvidia/tritonserver:23.09-py3

# Set the working directory
WORKDIR /app

# Copy the model repository structure into the container's expected location
# The /models directory is the default location Triton uses
COPY model_repository /models

# Command to run the Triton server
# --model-repository=/models points to the directory we copied
# --strict-model-config=false allows some flexibility (optional)
CMD ["tritonserver", "--model-repository=/models", "--log-verbose=1"]