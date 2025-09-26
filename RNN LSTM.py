model = models.Sequential([
    layers.Embedding(input_dim=5000, output_dim=64),
    layers.LSTM(64),
    layers.Dense(1, activation='sigmoid')
])
model.compile(optimizer='adam', loss='binary_crossentropy',
              metrics=['accuracy'])
