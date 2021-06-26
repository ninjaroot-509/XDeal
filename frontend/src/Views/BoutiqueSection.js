import React, { useState, useEffect, useRef } from 'react'
import request from '../Components/Common/HttpRequests'
import { getUser, getToken } from '../Components/Common/Auth/Sessions'
import { Link } from 'react-router-dom';
import OwlCarousel from 'react-owl-carousel';
import moment from 'moment';
import axios from 'axios'
import { useToasts } from 'react-toast-notifications';

const BoutiqueList = () => {
    const [widthpamnan, setWidthPam] = useState(window.innerWidth);
    const user = getUser()
    const token = getToken()
    // const userId = user.id

    const [boutique, setBoutique] = useState([])
    const [load, setLoad] = useState(false)
    // const [temp, setTemp] = useState(0)

    // useEffect(()=>{
    //     setInterval(()=>{
    //         setTemp((prevTemp)=>prevTemp+1)
    //     }, 300000)
    // }, [])

    // useEffect(()=>{
    //     getboutique()
    // }, [temp])

    useEffect(()=>{
        if (boutique.length === 0) {
            getboutique()
        }
    })


    const getboutique = () => {
        request.getBoutique().then(res => setBoutique(res))
    }

    useEffect(() => {
        window.addEventListener('resize', handleWindowSizeChange);
        return () => {
            window.removeEventListener('resize', handleWindowSizeChange);
        }
    }, []);

    const handleWindowSizeChange = () => {
            setWidthPam(window.innerWidth);
    }

    
    return (
        <>
            {/* <!--============= Hightlight Slider Section Starts Here =============--> */}
            <div className="browse-slider-section mt--140">
                <div className="container">
                    <div className="section-header-2 cl-white mb-4">
                        <div className="left">
                            <h6 className="title pl-0 w-100">parcourir nos boutiques les plus fréquents</h6>
                        </div>
                        <div className="slider-nav">
                            <Link to="/" className="bro-prev"><i className="fas fa-arrow-left"></i></Link>
                            <Link to="/" className="bro-next active"><i className="fas fa-arrow-right"></i></Link>
                        </div>
                    </div>
                    <div className="m--15">
                        <OwlCarousel loop autoplay dots={false} items={`${widthpamnan <= 650? 1 : widthpamnan <= 720? 2 : widthpamnan <= 850? 3 : widthpamnan <= 1000? 4 : 5}`} animateIn className="browse-slider owl-theme">
                        {boutique.map((item) =>
                            <Link key={item.id} to="/" className="browse-item">
                                <img src={item.image} alt={item.name} className="browse-item"/>
                                <span className="info">{item.name}</span>
                            </Link>
                        )}
                        </OwlCarousel>
                    </div>
                </div>
            </div>
            {/* <!--============= Hightlight Slider Section Ends Here =============--> */}
        </>
    )
}

export default BoutiqueList;

