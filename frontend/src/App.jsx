import { useEffect, useState } from "react";

function App() {
  const [icecreams, setIcecreams] = useState([]);
  const [cart, setCart] = useState([]);
  const [name, setName] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/icecreams")
      .then(res => res.json())
      .then(data => setIcecreams(data));
  }, []);

  const addToCart = (item) => {
    setCart([...cart, item]);
  };

  const placeOrder = () => {
    fetch("http://127.0.0.1:8000/orders", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        customer_name: name,
        items: cart,
        total: cart.reduce((s, i) => s + i.price, 0),
      }),
    })
      .then(res => res.json())
      .then(() => {
        alert("Order placed 🍦");
        setCart([]);
        setName("");
      });
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>🍦 Ice Cream Shop</h1>

      <input
        placeholder="Your name"
        value={name}
        onChange={e => setName(e.target.value)}
      />

      <h2>Menu</h2>
      {icecreams.map(item => (
        <div key={item.id}>
          <h4>{item.name} - ₹{item.price}</h4>
          <button onClick={() => addToCart(item)}>Add</button>
        </div>
      ))}

      <h2>Cart</h2>
      {cart.map((item, i) => (
        <p key={i}>{item.name}</p>
      ))}

      {cart.length > 0 && name && (
        <button onClick={placeOrder}>Place Order</button>
      )}
    </div>
  );
}

export default App;