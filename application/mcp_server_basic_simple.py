import logging
import sys
import datetime
from pytz import timezone

from mcp.server.fastmcp import FastMCP 

logging.basicConfig(
    level=logging.INFO,  # Default to INFO level
    format='%(filename)s:%(lineno)d | %(message)s',
    handlers=[
        logging.StreamHandler(sys.stderr)
    ]
)
logger = logging.getLogger("mcp-basic-simple")

try:
    mcp = FastMCP(
        name = "BasicTools",
        instructions=(
            "You are a helpful assistant. "
            "You can use tools for the user's question and provide the answer."
        ),
    )
    logger.info("MCP server initialized successfully")
except Exception as e:
        err_msg = f"Error: {str(e)}"
        logger.info(f"{err_msg}")

######################################
# Time
######################################
@mcp.tool()
def get_current_time(format: str="%Y-%m-%d %H:%M:%S")->str:
    """Returns the current date and time in the specified format"""
    logger.info(f"get_current_time --> format: {format}")
    
    format = format.replace("'", "")
    timestr = datetime.datetime.now(timezone('Asia/Seoul')).strftime(format)
    logger.info(f"timestr: {timestr}")
    
    return timestr

if __name__ =="__main__":
    print(f"###### main ######")
    mcp.run(transport="stdio")

def main():
    mcp.run(transport="stdio")