from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Bidirectional, LSTM, Dense, Dropout, BatchNormalization
from tensorflow.keras.regularizers import l2
from tensorflow.keras.optimizers import Adam

def build_bilstm_model(input_shape=(1, 8)):
    """
    Builds the BiLSTM model as described in the paper:
    - Input Layer: (1, 8)
    - BiLSTM Layer 1: 128 units, L2 regularization (kernel + recurrent), return_sequences=True, Dropout(0.35)
    - BiLSTM Layer 2: 64 units, ReLU activation, Batch Normalization
    - Dense Layer: 64 units, ReLU, Dropout(0.35)
    - Output Layer: 1 unit, Sigmoid
    Compiled with Adam optimizer and Binary Cross-Entropy loss.
    """
    model = Sequential([
        Input(shape=input_shape),

        # --- BiLSTM Layer 1 ---
        # 128 units with L2 regularization applied to both kernel and recurrent kernel.
        # return_sequences=True is required to pass sequences to the next BiLSTM layer.
        # Followed by Dropout(0.35) as specified in the paper.
        Bidirectional(LSTM(
            128,
            return_sequences=True,
            kernel_regularizer=l2(0.01),
            recurrent_regularizer=l2(0.01)
        )),
        Dropout(0.35),

        # --- BiLSTM Layer 2 ---
        # 64 units with ReLU activation as specified.
        # Note: Using implementation=1 ensures compatibility across CPU/GPU
        # since cuDNN does not support non-tanh activations natively.
        # Followed by Batch Normalization as specified.
        Bidirectional(LSTM(
            64,
            activation='relu',
            recurrent_activation='sigmoid',
            implementation=1
        )),
        BatchNormalization(),

        # --- Dense Layer ---
        # Fully connected layer with 64 units and ReLU activation.
        # Followed by Dropout(0.35) as specified.
        Dense(64, activation='relu'),
        Dropout(0.35),

        # --- Output Layer ---
        # Single neuron with Sigmoid activation for binary classification probability.
        Dense(1, activation='sigmoid')
    ])

    # Compile: Adam optimizer + Binary Cross-Entropy loss (as specified in the paper)
    model.compile(
        optimizer=Adam(learning_rate=0.001),
        loss='binary_crossentropy',
        metrics=['accuracy']
    )

    return model
