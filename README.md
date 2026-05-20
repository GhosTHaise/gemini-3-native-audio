# Gemini 3 Native Audio

## Overview
Gemini 3 Native Audio is a Python-based implementation of advanced audio processing agents using LiveKit and Google's Realtime models. It focuses on providing a high-performance, low-latency conversational experience with native audio capabilities.

## Features
- **Native Audio Support**: Leverages Google's latest Realtime models for high-fidelity audio interaction.
- **LiveKit Integration**: Built on top of the LiveKit Agents framework for robust RTC connectivity.
- **Built-in Tools**: Support for Google Search and Google Maps tools integrated directly into the assistant.
- **Multilingual**: Capable of switching languages dynamically based on user input.

## Installation Instructions
To set up the Gemini 3 Native Audio agent, follow these steps:

1. **Clone the repository**:
   ```bash
   git clone https://github.com/GhosTHaise/gemini-3-native-audio.git
   cd gemini-3-native-audio
   ```

2. **Set up a virtual environment and install dependencies**:
   ```bash
   uv sync
   ```

3. **Configuration**:
   Create a `.env.local` file in the root directory and add your credentials:

   ```bash
   # LiveKit Configuration
   LIVEKIT_URL=<your-livekit-url>
   LIVEKIT_API_KEY=<your-api-key>
   LIVEKIT_API_SECRET=<your-api-secret>

   # Google AI Configuration
   GOOGLE_API_KEY=<your-google-api-key>
   ```

   *Note: You can get your Google API key from the [Google AI Studio](https://aistudio.google.com/).*

## Usage Examples
To start the agent in development mode:

```bash
uv run python agent.py dev
```

To run the agent server:

```bash
uv run python agent.py start
```

## Project Structure
- `agent.py`: The main entry point containing the `Assistant` class and LiveKit server logic.
- `pyproject.toml`: Project metadata and dependency definitions.
- `.env.local`: Local environment configuration (not tracked by git).

## Contributing
Contributions are welcome! Please feel free to submit a Pull Request to improve this project 👌.
