import pandas as pd
import plotly.express as px

# Test the fixed Plotly code
def test_plotly_fix():
    # Create sample data
    data = {'Category': ['A', 'B', 'C'], 'Values': [10, 20, 15]}
    df = pd.DataFrame(data)
    
    # Test the correct Plotly method
    fig = px.bar(df, x='Category', y='Values', title="Test Chart")
    fig.update_xaxes(tickangle=45)  # This should work
    
    print("✅ Plotly fix working correctly!")
    print("✅ update_xaxes method executed successfully")
    
    return True

if __name__ == "__main__":
    try:
        test_plotly_fix()
        print("✅ All tests passed - Streamlit app should work now!")
    except Exception as e:
        print(f"❌ Error: {e}")