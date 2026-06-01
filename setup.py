"""
Setup script for Stock Report Bot
"""
import os
import subprocess
import sys
from pathlib import Path

print("=" * 60)
print("Stock Report Bot - Setup Script")
print("=" * 60)


def check_python_version():
    """Check Python version"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")


def check_env_file():
    """Check if .env file exists"""
    if not Path(".env").exists():
        print("❌ .env file not found")
        print("Please create .env file based on .env.example")
        sys.exit(1)
    print("✅ .env file found")


def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed")
    except Exception as e:
        print(f"❌ Error installing dependencies: {e}")
        sys.exit(1)


def setup_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = [
        "logs",
        "uploads",
        "chroma_data",
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"  ✅ {directory}/")


def setup_database():
    """Setup database"""
    print("\n🗄️ Setting up database...")
    
    try:
        # Check if PostgreSQL is available
        db_url = os.getenv("DATABASE_URL")
        if "postgresql" in db_url:
            print("  ℹ️ PostgreSQL database configured")
            print("  Make sure your PostgreSQL server is running")
        
        # Create tables
        print("  Creating database tables...")
        subprocess.check_call([sys.executable, "init_db.py"])
        print("✅ Database setup complete")
        
    except Exception as e:
        print(f"❌ Error setting up database: {e}")
        print("  Note: Make sure your database server is running")


def verify_config():
    """Verify configuration"""
    print("\n🔧 Verifying configuration...")
    
    required_vars = [
        "TELEGRAM_TOKEN",
        "OPENAI_API_KEY",
        "DATABASE_URL",
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("Please update your .env file")
        sys.exit(1)
    
    print("✅ All required environment variables are set")


def main():
    """Run setup"""
    try:
        check_python_version()
        check_env_file()
        install_dependencies()
        setup_directories()
        verify_config()
        setup_database()
        
        print("\n" + "=" * 60)
        print("✅ Setup complete!")
        print("=" * 60)
        print("\nYou can now start the bot with:")
        print("  python main.py")
        print("\nOr use:")
        print("  python -m telegram.ext.bot main.py")
        
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
