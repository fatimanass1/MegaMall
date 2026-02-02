
// handle login via fetch API
function handleLogin() {
    const email = document.getElementById('emailInputLogin').value;
    const password = document.getElementById('passwordInputLogin').value;
    const errorMessageElement = document.getElementById('errorMessageSignIn'); 

    if (errorMessageElement) {
        errorMessageElement.textContent = '';
        errorMessageElement.style.display = 'none';
        errorMessageElement.style.color = 'red';
    }

    fetch('/auth/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            email: email,
            password: password
        })
    })
    .then(response => {
        if (!response.ok) {
            return response.json().then(errorData => {
                throw new Error(errorData.message || `Login failed with status: ${response.status}`);
            });
        }
        return response.json();
    })
    .then(data => {
        if (data.redirect) {
            window.location.href = data.redirect;
        } else {
             console.log("Login successful, but no redirect path provided.");
        }
    })
    .catch(error => {
        console.error('SignIn Error:', error);

        const displayMessage = error.message || "An unknown network error occurred.";

        if (errorMessageElement) {
            errorMessageElement.textContent = displayMessage;
            errorMessageElement.style.display = 'block'; 
        } else {
            alert(displayMessage);
        } 
    });
}

document.getElementById('signInButton').addEventListener('click', function (event) {
    event.preventDefault();
    handleLogin();
});

// handle signup via fetch API
function handleSignup() {
    const email = document.getElementById('emailInputSignup').value;
    const password = document.getElementById('passwordInputSignup').value;
    const username = document.getElementById('usernameInputSignup').value;
    const errorMessageElement = document.getElementById('errorMessageSignUp');

    if (errorMessageElement) {
        errorMessageElement.textContent = '';
        errorMessageElement.style.display = 'none';
        errorMessageElement.style.color = 'red'; }

    fetch('/auth/register', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            email: email,
            password: password,
            username: username
        })
    })
    .then(response => {
        if (!response.ok) {
            return response.json().then(errorData => {
                throw new Error(errorData.message || `HTTP error! Status: ${response.status}`);
            });
        }
        return response.json();
    })
    .then(data => {
        if (data.redirect) {
            window.location.href = data.redirect;
        } else {
             console.log("Registration successful, but no redirect path provided.");
        }
    })
    .catch(error => {
        // --- ERROR HANDLING: SHOW MESSAGE ---
        console.error('Signup Error:', error);

        const displayMessage = error.message || "An unknown network error occurred.";

        if (errorMessageElement) {
            errorMessageElement.textContent = displayMessage;
            errorMessageElement.style.display = 'block'; 
        } else {
            alert(displayMessage);
        }
    });
}

document.getElementById('signUpButton').addEventListener('click', function (event) {
    event.preventDefault();
    handleSignup();
});