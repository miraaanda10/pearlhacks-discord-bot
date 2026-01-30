const WebSocket = require('ws');

// Create a WebSocket server that listens on port 8080
const wss = new WebSocket.Server({ port: 8080 });

// When a client connects to the WebSocket server
wss.on('connection', ws => {
    console.log('Client connected');

    // Send data to the client every 5 seconds (you can push data based on your needs)
    setInterval(() => {
        const data = JSON.stringify({ event: 'newData', message: 'Hello from WebSocket Server!' });
        ws.send(data);
    }, 5000);

    // Listen for messages from the client
    ws.on('message', message => {
        console.log(`Received message from client: ${message}`);
    });

    // Handle connection close
    ws.on('close', () => {
        console.log('Client disconnected');
    });
});

const { Client, GatewayIntentBits } = require('discord.js');
const WebSocket = require('ws');

// Create a new Discord client instance
const client = new Client({ intents: [GatewayIntentBits.Guilds, GatewayIntentBits.GuildMessages, GatewayIntentBits.MessageContent] });

// Connect to the WebSocket server
const ws = new WebSocket('ws://localhost:8080');  // Replace with your actual WebSocket server URL

// When the WebSocket connection is open
ws.on('open', () => {
    console.log('Connected to WebSocket server');
});

// When the WebSocket receives a message from the server
ws.on('message', (data) => {
    console.log(`Received data from WebSocket server: ${data}`);

    // Parse the incoming data (assuming JSON format)
    const parsedData = JSON.parse(data);

    // Based on the received data, send a message to a Discord channel
    if (parsedData.event === 'newData') {
        // Send a message to a specific channel (replace 'CHANNEL_ID' with your actual channel ID)
        const channel = client.channels.cache.get('CHANNEL_ID');
        if (channel) {
            channel.send(parsedData.message);
        } else {
            console.error('Channel not found');
        }
    }
});

// When the bot is ready
client.once('ready', () => {
    console.log('Discord bot is ready!');
});

// Log in to Discord with your bot token
client.login('YOUR_DISCORD_BOT_TOKEN');