const mongoose = require('mongoose');

const connectDB = async () => {
  const envUri = process.env.MONGO_URI?.trim() || process.env.MONGODB_URI?.trim();
  const localUri = 'mongodb://127.0.0.1:27017/todo-app';
  const mongoUri = envUri || localUri;
  const source = process.env.MONGO_URI ? 'MONGO_URI' : process.env.MONGODB_URI ? 'MONGODB_URI' : 'default local URI';

  try {
    await mongoose.connect(mongoUri);
    console.log(`Connected to MongoDB via ${source}: ${mongoUri}`);
    return;
  } catch (error) {
    console.warn(`MongoDB connection failed for ${mongoUri}:`, error.message);
    if (envUri && mongoUri !== localUri) {
      console.warn('Falling back to local MongoDB...');
      try {
        await mongoose.connect(localUri);
        console.log(`Connected to local MongoDB: ${localUri}`);
        return;
      } catch (localError) {
        console.error('Fallback local MongoDB connection failed:', localError.message);
      }
    }
    console.error('Unable to connect to MongoDB. Start MongoDB or update server/.env.');
    process.exit(1);
  }
};

module.exports = connectDB;
