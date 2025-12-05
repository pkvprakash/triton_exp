# triton_client.py

import tritonclient.http as httpclient
import numpy as np

# Configuration
MODEL_NAME = "xgboost_model"
SERVER_URL = "localhost:8000"
N_FEATURES = 150
BATCH_SIZE = 100 # Your desired micro-batch size

# 1. Create dummy input data (100 samples of 150 features)
input_data = np.random.rand(BATCH_SIZE, N_FEATURES).astype(np.float32)

try:
    # 2. Initialize HTTP client
    client = httpclient.InferenceServerClient(url=SERVER_URL)
    
    # 3. Define the input tensor
    # The name must match the 'name' defined in config.pbtxt (i.e., "input__0")
    infer_input = httpclient.InferInput("input__0", input_data.shape, "FP32")
    infer_input.set_data_from_numpy(input_data, binary_data=True)

    # 4. Define the output tensor
    # The name must match the 'name' defined in config.pbtxt (i.e., "output__0")
    infer_output = httpclient.InferRequestedOutput("output__0", binary_data=True)

    # 5. Send the inference request
    response = client.infer(
        model_name=MODEL_NAME,
        inputs=[infer_input],
        outputs=[infer_output]
    )

    # 6. Process the output
    output_array = response.as_numpy("output__0")
    
    print(f"Successfully received response from Triton for model: {MODEL_NAME}")
    print(f"Input batch shape: {input_data.shape}")
    print(f"Output shape (Batch x Classes): {output_array.shape}")
    print(f"Example prediction (probabilities for 2 classes): {output_array[0]}")

except Exception as e:
    print(f"Error during inference: {e}")