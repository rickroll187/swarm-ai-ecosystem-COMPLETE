"""Model utility functions"""
import torch
import joblib

def save_pytorch_model(model, path):
    torch.save(model.state_dict(), path)

def load_pytorch_model(model_class, path):
    model = model_class()
    model.load_state_dict(torch.load(path))
    return model

def save_sklearn_model(model, path):
    joblib.dump(model, path)

def load_sklearn_model(path):
    return joblib.load(path)
