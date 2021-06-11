import React, { useState } from 'react'
import { Link } from 'react-router-dom';
import './auth.css'
import { setUserSession } from '../Components/Common/Auth/Sessions'
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';
import addNotification from 'react-push-notification';

const Login = () => {

    const [username, setUsername] = useState('')
    const [password, setPassword] = useState('')
    const [load, setLoad] = useState(false)
    const { addToast } = useToasts()

    const handleLoginSubmit = (ev) => {
        ev.preventDefault();

        if (username && password) {
            setLoad(true)
            const config = { headers: { 'Content-Type': 'application/json' } }
            const body = JSON.stringify({ username, password })
            axios.post( 'http://localhost:8000/api/auth/login', body, config)
            .then(res => { 
                setUserSession(res.data.token, res.data.user, res.data.profile);       // LOGIN OK redirect 
                addNotification({
                    title: 'Warning',
                    subtitle: 'QuizaPay!',
                    message: "Bienvenue " + '' + res.data.user.username,
                    theme: 'darkblue',
                    native: true // when using native, your OS will handle theming.
                })
                addToast("Bienvenue " + '' + res.data.user.username, {appearance: 'success', autoDismiss: true})
                window.location.reload()
                setLoad(false)
                })
                .catch(err => {
                    setLoad(false)
                    addToast("Erreur! Nom d'utilisateur ou mot de passe invalide.", {appearance: 'error', autoDismiss: true})
                })
        } else {
            addToast("Nom d'utilisateur ou mot de passe manquant!", {appearance: 'warning', autoDismiss: true})
        }
    }
    const handleInputChange = (ev) => {
        if (ev.target.name === 'username') setUsername(ev.target.value)
        else if (ev.target.name === 'password') setPassword(ev.target.value)
    }
    return (
        <div className="container-login100">
            <div className="wrap-login100 p-t-0 p-b-20">
                <form onSubmit={handleLoginSubmit} className="login100-form validate-form">
                    <span className="login100-form-title p-b-37">
                        S'identifier
                    </span>

                    <div className="wrap-input100 validate-input m-b-20" data-validate="Entrez votre nom d'utilisateur">
                        <input className="input100" type="text" name="username" onChange={handleInputChange} value={username} placeholder="Entrez votre nom d'utilisateur" />
                        <span className="focus-input100"></span>
                    </div>

                    <div className="wrap-input100 validate-input m-b-25" data-validate="Entrer le mot de passe">
                        <input className="input100" type="password" name="password" onChange={handleInputChange} value={password} placeholder="Entrer le mot de passe" />
                        <span className="focus-input100"></span>
                    </div>

                    <div className="container-login100-form-btn">
                        <button disabled={load} type="submit" className="login100-form-btn">
                            Connecter
                        </button>
                    </div>

                    <div className="text-center p-t-40 p-b-15">
                        <span className="txt1">
                            Ou connectez-vous avec
                        </span>
                    </div>

                    <div className="flex-c p-b-30">
                        <a href="#" className="login100-social-item">
                        <img src={process.env.PUBLIC_URL + '/static/assets/img/icons/icon-google.png' } alt="Google" />
                        </a>

                        <a href="#" className="login100-social-item">
                            <i className="fab fa-facebook-f"></i>
                        </a>
                    </div>

                    <div className="btn-animated text-center">
                        Vous êtes nouveau?
                    </div>
                    <div className="text-center p-b-5">
                        <Link to="/register" className="txt2 hov1">
                            Creer un compte !?
                        </Link>
                    </div>
                </form>


            </div>
        </div>
    )
}
export default Login